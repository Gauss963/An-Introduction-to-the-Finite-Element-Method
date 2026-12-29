from base import *
edit(535,(r'\bookfig{9.2.1}',r'\bookfig{9.2.1}'))
edit(539,('x_0','s_0'),('x_1','s_1'),('x_2','s_2'))
edit(540,('L_2L_3(3L_3 - 1),','L_2L_3(3L_2 - 1),'))
edit(538,('Fig.~9.2.4(a)','Fig. 9.2.4(a)'))
for i in list(pages):
 if i>540:del pages[i]
from finalize import finish
finish()
