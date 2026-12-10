function Para(el)
  if #el.content == 1 and el.content[1].text == "REFSHERE" then
    return {pandoc.Header(1, "References"), pandoc.Div({}, {id="refs"})}
  end
end
