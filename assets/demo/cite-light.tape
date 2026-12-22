# Check the citation metadata and print the citation GitHub would show, from the repository root.
# Needs uv (uvx fetches cffconvert once). Recorded with charmbracelet/vhs: vhs assets/demo/cite-light.tape
Output assets/demo/cite-light.gif
Set Shell "bash"
Set FontSize 14
Set Width 1200
Set Height 300
Set Padding 24
Set Theme "Builtin Light"
Set TypingSpeed 35ms
Env PS1 "$ "
Hide
Type "clear" Enter
Show
Type "uvx cffconvert --validate" Enter
Sleep 6s
Type "uvx cffconvert -f apalike" Enter
Sleep 6s
