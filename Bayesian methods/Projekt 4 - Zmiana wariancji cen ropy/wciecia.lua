local WCIECIE = "\\noindent\\hspace*{1.5em}"

local function pomin(blok)
  local pierwszy = blok.content[1]
  if pierwszy == nil then return true end
  if #blok.content == 1 and pierwszy.t == "Image" then return true end
  if pierwszy.t == "Math" then return true end
  if pierwszy.t == "Str" then
    local litera = pandoc.text.sub(pierwszy.text, 1, 1)
    if pandoc.text.lower(litera) == litera and pandoc.text.upper(litera) ~= litera then return true end
  end
  if (pierwszy.t == "Emph" or pierwszy.t == "Strong") and blok.content[2] and blok.content[2].t == "Space"
     and blok.content[3] and blok.content[3].t == "Str" and blok.content[3].text:match("^[-–—]") then
    return true
  end
  return false
end

function Pandoc(doc)
  for _, blok in ipairs(doc.blocks) do
    if blok.t == "Para" and not pomin(blok) then
      local pierwszy = blok.content[1]
      if pierwszy.t == "RawInline" then
        if pierwszy.text:match("^\\vspace") then
          local i = 2
          while blok.content[i] and (blok.content[i].t == "SoftBreak" or blok.content[i].t == "Space") do
            i = i + 1
          end
          local nastepny = blok.content[i]
          if nastepny and nastepny.t ~= "RawInline" and nastepny.t ~= "Math" then
            table.insert(blok.content, i, pandoc.RawInline("latex", WCIECIE))
          end
        end
      else
        table.insert(blok.content, 1, pandoc.RawInline("latex", WCIECIE))
      end
    end
  end
  return doc
end
