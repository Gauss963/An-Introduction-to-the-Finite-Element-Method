from base import *
edit(535,(r'\bookfig{9.2.1}',r'\bookfig{9.2.1}'))
for i in list(pages):
 if i>536:del pages[i]
from finalize import finish
finish()
