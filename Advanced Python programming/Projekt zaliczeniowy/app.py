import streamlit as st
import pandas as pd
import altair as alt
from data.loader import DataLoader
from data.constants import seasons, country_codes, stats
from analysis.teamstats import TeamStatsAnalysis
from analysis.trends import TeamTrendsAnalysis
from analysis.results import ResultsAnalysis
from betting.favorite import FavoriteStrategy
from betting.high_odds import HighOddsStrategy



st.set_page_config(page_title="Analiza danych piłkarskich", layout="wide")
st.title("Analiza danych piłkarskich")

with st.sidebar:
    st.header("Załadowanie danych")

    country = st.selectbox("Liga", list(country_codes.keys()))
    season_label = st.selectbox("Sezon", list(seasons.keys()))
    season = seasons[season_label]

    if st.button("Wczytaj dane"):
        loader = DataLoader()
        try:
            elapsed, dataset = loader.load(season, country)
        except Exception as e:
            st.error(f"Nie udało się wczytać danych: {e}")
        else:
            st.session_state.dataset = dataset
            st.success(f"Dane wczytane ({elapsed:.2f} s)")


if "dataset" not in st.session_state:
    st.info("Wybierz ligę i sezon")
    st.stop()


dataset = st.session_state.dataset

if not dataset.matches:
    st.warning("Brak rozegranych meczów w wybranym sezonie.")
    st.stop()

teams = dataset.teams()

tab_main, tab_stats, tab_bets, tab_text = st.tabs([
    "Analiza ogólna",
    "Analiza statystyk",
    "Strategie obstawiania",
    "Opis"
])

with tab_main:
    st.subheader("Tabela meczów")

    df_table = pd.DataFrame([
        {
            "HomeTeam": m.home_team,
            "AwayTeam": m.away_team,
            "FTHG": m.fthg,
            "FTAG": m.ftag
        }
        for m in dataset.matches
    ])

    st.dataframe(df_table, width="stretch")

    st.subheader("Rozkład wyników meczów w lidze")

    league_results = ResultsAnalysis(dataset).league_results()
    league_df = pd.DataFrame({
        "Wynik": ["Wygrana gospodarzy", "Remis", "Wygrana gości"],
        "Liczba": [league_results["H"], league_results["D"], league_results["A"]]
    })

    chart = alt.Chart(league_df).mark_bar().encode(
        x=alt.X("Wynik", sort=["Wygrana gospodarzy", "Remis", "Wygrana gości"]),
        y=alt.Y("Liczba", title="Liczba meczów"),
        tooltip=["Wynik", "Liczba"]
    )

    st.altair_chart(chart, width="stretch")

    st.subheader("Wyniki wybranej drużyny")

    team = st.selectbox(
        "Wybierz drużynę",
        teams,
        key="team_main"
    )

    wins = draws = losses = 0
    for m in dataset.matches:
        pts = m.points_for(team)
        if pts == 3:
            wins += 1
        elif pts == 1:
            draws += 1
        elif pts == 0:
            losses += 1

    col1, col2, col3 = st.columns(3)
    col1.metric("Wygrane", wins)
    col2.metric("Remisy", draws)
    col3.metric("Porażki", losses)

    wdl_df = pd.DataFrame({
        "Wynik": ["Wygrane", "Remisy", "Porażki"],
        "Liczba": [wins, draws, losses]
    })

    chart = alt.Chart(wdl_df).mark_bar().encode(
        x=alt.X("Wynik", sort=["Wygrane", "Remisy", "Porażki"]),
        y=alt.Y("Liczba", title="Liczba meczów"),
        color=alt.Color(
            "Wynik",
            scale=alt.Scale(
                domain=["Wygrane", "Remisy", "Porażki"],
                range=["green", "steelblue", "firebrick"]
            ),
            legend=None
        ),
        tooltip=["Wynik", "Liczba"]
    ).properties(
        title=f"Wyniki drużyny: {team}"
    )

    st.altair_chart(chart, width="stretch")
    trend_analysis = TeamTrendsAnalysis(dataset)
    trend = trend_analysis.points_trend(team)

    trend_df = pd.DataFrame({
        "Numer meczu": range(1, len(trend) + 1),
        "Punkty": trend
    })

    st.subheader("Trend punktów")
    chart = alt.Chart(trend_df).mark_line(point=True).encode(
        x="Numer meczu",
        y="Punkty",
        tooltip=["Numer meczu", "Punkty"]
    )

    st.altair_chart(chart, width="stretch")
with tab_stats:
    st.subheader("Statystyki drużyn")

    team = st.selectbox("Drużyna", teams, key="team_stats")
    stat_name = st.selectbox("Statystyka", list(stats.keys()))

    stats_analysis = TeamStatsAnalysis(dataset)
    avg = stats_analysis.avg_stat_for_team(team, stat_name)

    st.metric("Średnia na mecz", round(avg, 2))

    st.subheader("Porównanie drużyn")

    selected_teams = st.multiselect(
        "Wybierz drużyny",
        teams,
        default=[team]
    )

    if not selected_teams:
        st.info("Nie wybrano żadnej drużyny do porównania.")
    else:
        compare_df = pd.DataFrame({
            "Drużyna": selected_teams,
            "Średnia": [
                round(
                    stats_analysis.avg_stat_for_team(t, stat_name),
                    2
                )
                for t in selected_teams
            ]
        })

        chart = alt.Chart(compare_df).mark_bar().encode(
            x=alt.X("Drużyna", sort="-y"),
            y=alt.Y("Średnia", title="Średnia na mecz"),
            tooltip=["Drużyna", "Średnia"]
        )

        st.altair_chart(chart, width="stretch")

with tab_bets:
    st.subheader("Strategie obstawiania")

    strategy_name = st.radio(
        "Strategia",
        ["Zawsze na faworyta", "Kurs > 5"]
    )

    strategy = (
        FavoriteStrategy()
        if strategy_name == "Zawsze na faworyta"
        else HighOddsStrategy()
    )

    history = strategy.simulate(dataset)

    profit_df = pd.DataFrame({
        "Numer meczu": range(1, len(history) + 1),
        "Kapitał": history
    })

    col1, col2, col3 = st.columns(3)
    col1.metric("Liczba zakładów", strategy.bets_placed)
    col2.metric("Zysk / strata ($)", round(strategy.total_profit, 2))
    col3.metric("ROI (%)", round(strategy.roi(), 2))

    if strategy.bets_placed == 0:
        st.info("Brak meczów z kursami Bet365 spełniającymi warunki strategii.")

    chart = alt.Chart(profit_df).mark_line(point=True).encode(
        x="Numer meczu",
        y="Kapitał",
        tooltip=["Numer meczu", "Kapitał"]
    )

    st.altair_chart(chart, width="stretch")

    st.caption(
        "Zawsze na faworyta: 1\\$ na wynik z najniższym kursem w każdym meczu z kompletem kursów. "
        "Kurs > 5: 1\\$ na pierwszy wynik z kursem powyżej 5 (gospodarze, remis, goście), najwyżej jeden zakład na mecz."
    )

with tab_text:
    st.header("**Opis projektu**")

    st.subheader("**Analiza danych piłkarskich z użyciem biblioteki Streamlit**")

    st.markdown("""
        Aplikacja działa na danych piłkarskich i pozwala na analizę ligi i sezonu wybieranych przez użytkownika. Na program składają się 3 główne elementy, ogólna analiza, analiza wybranej przez użytkownika statystyki oraz symulacji obstawiania. Każdy z elementów posiada interaktywne elementy umożliwiające użytkownikowi wybieranie interesujących go drużyn bądź statystyki
        Wykresy i tabele także są interaktywne, możliwe do powiększenie, a także pobrania.""")
        
    st.header("**Opis funkcjonalności**")
        
    st.subheader("**Wczytanie danych**")
        
    st.markdown("""Aby przejść do właściwej aplikacji, należy najpierw wybrać ligę piłkarską (angielską, niemiecką, hiszpańską, włoską lub francuską), która interesuje użytkownika oraz sezon (od 05/06 do 25/26), a następnie nacisnąć przycisk „Wczytaj dane”. Po wykonaniu tych czynności następuje automatyczne pobranie interesujących użytkownika danych z strony https://www.football-data.co.uk. Dodatkowo w przypadku braku żadnych komplikacji wyświetlane są dodatkowe komunikaty informujące użytkownika o poprawnym wczytaniu danych oraz o czasie wykonania operacji pobierania.""")
        
    st.subheader("Podział aplikacji")
        
    st.markdown("Aplikacja składa się z trzech głównych elementów:")

    st.markdown("- Analiza ogólna")
    st.markdown("- Analiza statystyk")
    st.markdown("- Symulacja obstawiania")

    st.markdown('''
    <style>
    [data-testid="stMarkdownContainer"] ul{
        list-style-position: inside;
    }
    </style>
    ''', unsafe_allow_html=True)
        
    st.subheader("**Analiza ogólna**")
        
    st.markdown("""Analiza ogólna, skupia się na ogólnym przedstawieniu danych, pod względem wyników meczów dla całej ligi jak i dla poszczególnych drużyn, wybieranych przez użytkownika. 
        Na samej górze użytkownikowi przedstawiony zostaje podgląd pobranych danych składający się wszystkich pobranych wyników meczów piłkarskich. Umożliwia to zapoznanie się z ich liczbą, a dodatkowo potwierdza poprawność procesu pobierania. Dodatkowo poniżej podglądu wyświetlany jest wykres słupkowy, który obrazuje rozkład wyników meczów analizowanej ligi w wybranym sezonie dzieląc je na wygraną gospodarza, remis oraz wygraną gości.
        Następną sekcją analizy ogólnej jest część, dzięki której użytkownik może skupić się na wynikach interesującej go drużyny. Jej wybór jest możliwy dzięki rozwijanej liście. Po zaznaczeniu jednego z klubów wyświetlane są dwa wykresy. Pierwszy z nich pokazuje rozkład wyników meczów tego zespołu, natomiast drugi – liczbę punktów kształtującą się na przestrzeni badanego sezonu.""")
        
    st.subheader("**Analiza statystyk**")
        
    st.markdown("""W analizie statystyk, użytkownik wybiera interesującą go drużynę spośród pobranych danych oraz statystykę do analizy (gole, strzały, strzały celne, żółte kartki, czerwone kartki), a program wyświetla jej średnią meczową dla zaznaczonego zespołu. Dodatkowo możliwe jest dokonanie zestawienia pomiędzy wybranym klubem, a jego ligowymi rywalami w zakresie wybranej statystyki meczowej, co ukazane jest na wykresie słupkowym, którego wielkość można zmieniać za pomocą rozwijanej listy.""")
        
    st.subheader("**Symulacja obstawiania**")
        
    st.markdown("""Ostatnim elementem jest symulacja obstawiania. Aplikacja daje możliwość sprawdzenia skuteczności zaimplementowanych dwóch prostych strategii obstawiania meczów. Pierwsza polega na stawianiu dolara na każdy mecz, na drużynę, która miała niższy kurs (czyli faworyta wytypowanego przez bukmachera – w przypadku tej aplikacji Bet365). W drugiej, brane są pod uwagę jedynie mecze, gdzie jeden z wyników (wygrana, remis lub porażka) miała kurs wynoszący powyżej 5. Dodatkowo dla każdej z tych strategii aplikacja symuluje liczbę postawionych zakładów, zysk oraz ROI, czyli stopę zwrotu inwestycji osiągniętą na przestrzeni wybranego sezonu danej ligi piłkarskiej. Ponadto na wykresie ukazana jest zmiana kapitału w czasie.""")
