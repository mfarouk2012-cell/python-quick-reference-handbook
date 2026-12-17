from importlib.metadata import version
from pygments.lexers import get_lexer_by_name

lexer = get_lexer_by_name("python")
print(version("Pygments"))
print(lexer.name)
