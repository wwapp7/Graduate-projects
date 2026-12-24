![R Markdown](../../.github/badges/r-markdown.svg) ![Data Mining](../../.github/badges/data-mining.svg) ![Cluster Analysis](../../.github/badges/cluster-analysis.svg) ![Dimensionality Reduction](../../.github/badges/dimensionality-reduction.svg) ![K-means](../../.github/badges/k-means.svg) ![Gaussian Mixture Model](../../.github/badges/gaussian-mixture-model.svg) ![DBSCAN](../../.github/badges/dbscan.svg)

# Project 2: Customer segmentation based on purchase behaviour

[View the full interactive HTML report](https://wwapp7.github.io/Graduate-projects/Data%20mining%20in%20business/Projekt%202%20-%20Segmentacja/Segmentacja-gospodarstw-domowych.html)

A market segmentation project in R Markdown. It groups 600 Indian households by their bath soap purchase behaviour and describes the resulting segments with demographic variables and brand shares that were not used for clustering.

The report is written in Polish.

## My contribution

- Wrote all of the code and made the methodological decisions
- Wrote most of the descriptions and interpretations
- Prepared the final report in R Markdown

## Key findings

- Four clustering methods were compared on the first nine principal components (81.4% of variance). **k-means** gave the best separated segments: mean silhouette 0.135 (hierarchical 0.107, GMM 0.029) and Calinski–Harabasz index 84.61 (67.55 and 27.33).
- DBSCAN failed to segment the data: 597 of 600 households were assigned to a single cluster, which indicates the absence of density-separated groups.
- Agreement between the partitions was low (ARI 0.01–0.31), so the segment boundaries depend on the algorithm.
- The k-means segments are separated mainly by socioeconomic status and brand structure:
  - **Cluster 1** – the least affluent segment (51.1% in class D/E), strongly loyal to Lifebuoy (52.5% of volume);
  - **Cluster 2** – the most affluent segment (78.2% in classes A or B), dispersed across brands, with the highest shares of Cinthol, Pears and Dettol;
  - **Cluster 3** – middle status, with the highest share of Lux (37.0%);
  - **Cluster 4** – middle status, with the largest share of purchases outside the main brands (68.7%).
- Gender, age, children and household size hardly differ between the segments.

## Methods

- Demographic non-responses coded as 0 treated as a separate category
- Winsorisation of purchase volume variables at the 1st and 99th percentiles
- Removal of derived ratios, a near-zero-variance share (`prop_dzieci`) and a redundant share (`prop_karbolowe`, r ≈ 1 with the economy price category)
- z-score standardisation of quantitative variables and centred log-ratio (CLR) transformation of each compositional block (promotions, price categories, product propositions)
- Principal component analysis (9 components explaining over 80% of variance)
- Number of clusters: elbow method, silhouette, gap statistic and the project requirement of at least four segments
- Clustering: Ward's hierarchical clustering, k-means, Gaussian mixture model and DBSCAN
- Comparison: Adjusted Rand Index, silhouette width and Calinski–Harabasz index
- Profiling with demographic variables, the affluence index and brand shares

## Data Sources and Licensing

The project uses the **BathSoap** dataset from the book *Data Mining for Business Analytics* by G. Shmueli, P. C. Bruce, N. R. Patel and co-authors (Wiley). The data come from a household panel survey on the Indian bath soap market (IMRB / CRISA).

- **Observations:** 600 households
- **Data file:** `data/BathSoap.xls` (sheet `DM_Sheet`)

The dataset is not redistributed within this repository due to unconfirmed redistribution rights. It is available to readers of the book through its companion materials. See [data/README.md](data/README.md) for the expected file name and location.

**Attribution:** Shmueli, G. et al., *Data Mining for Business Analytics*, Wiley – BathSoap dataset.
Own calculations and visualisations.

## Running the report

Install the required packages:

```r
install.packages(c("cluster", "clusterSim", "corrplot", "dbscan", "dplyr", "e1071",
                   "factoextra", "ggcorrplot", "ggplot2", "gridExtra", "kableExtra",
                   "knitr", "mclust", "readxl", "reshape2", "rmarkdown",
                   "rmdformats", "scales", "svglite", "tidyr"))
```

Place `BathSoap.xls` in the `data/` folder. Then open `Segmentacja-gospodarstw-domowych.Rmd` in RStudio and click **Knit**, or run:

```r
rmarkdown::render("Segmentacja-gospodarstw-domowych.Rmd")
```

The rendered report is an HTML page with a light and dark mode, collapsible code and a table of contents.

## Course

Data mining in business (Eksploracja danych w biznesie), AGH University of Krakow, Faculty of Management, June 2026

## Authors

Wojciech Kantor, Wiktor Wójcik
