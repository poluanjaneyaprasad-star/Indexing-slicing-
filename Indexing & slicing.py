Python 3.14.1 (tags/v3.14.1:57e0d17, Dec  2 2025, 14:05:07) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.


#positivve indexing

a="i am in class"
a[8]+a[9]+a[10]+a[11]+a[12]
'class'
a[1]+a[2]+a[3]
' am'
a[0]
'i'
a[6]+a[7]
'n '
a[6]+a[7]+a[8]
'n c'
a="simple is better than complex""
SyntaxError: unterminated string literal (detected at line 1)
a="simple is better than complex"
a[11]+a[12]+a[13]+a[14]+a[15]+a[16]
'etter '
a[10]+a[11]+a[12]+a[13]+a[14]+a[15]+a[16]
'better '
a[18]+a[19]+a[20]+a[21]
'han '
>>> a[17]+a[18]+a[19]+a[20]+a[21]
'than '
>>> b="iam learning python"
>>> a[13]+a[14]+a[15]+a[16]+a[17]+a[18]
'ter th'
>>> b[13]+b[14]+b[15]+b[16]+b[17]+b[18]
'python'
>>> b[4]+b[5]+b[6]+b[7]+b[8]+b[9]+b[10]+b[11]
'learning'
>>> #negative indexing
>>> a="i love python"
>>> a[-6]+a[-5]+a[-4]+a[-3]+a[-2]+a[-1]
'python'
>>> a="vijayawada is a royal city"
>>> a[-10]+a[-9]+a[-8]+a[-7]+a[-6]
'royal'
>>> a[-4]+a[-3]+a[-2]+a[-1]
'city'
>>> a[-15]+a[-14]
'is'
>>> b="vizag is a city of destiny"
>>> b[-7]+b[-6]+b[-5]+b[-4]+b[-3]+b[-2]+b[-1]
'destiny'
>>> #slicing
>>> a="codegnan"
>>> a[0:4]
'code'
>>> a[4:8]
'gnan'
>>> a[:4]
'code'
>>> a[:8]
'codegnan'
>>> a[4:]
'gnan'
>>> a="codegnan it solutions"
>>> a[9:11]
'it'
>>> a[4:8]
'gnan'
a[12:19]
'solutio'
b="python full stack course"
b[7:11]
'full'
b[:6]
'python'
a[0:6]
'codegn'

#Negative slicing
a="work hard until you succeed"
a[17:12]
''
a[-17:-12]
'until'
a[-22:-18]
'hard'
a[-27:-23]
'work'
a[-11:-8]
'you'
a[-7:-0]
''
a[-7:-1]
'succee'
a[-7:]
'succeed'
a="time is very precious"
a[-13:-9]
'very'
a[-21:-17]
'time'
a[-8:]
'precious'
a="data science"
a[::]
'data science'
a[::1]
'data science'
a[::3]
'dacn'
a[::2]
'dt cec'
a="machine learing"
a[::4]
'mili'
a[3:8]
'hine '
a[::6]
'mei'
a[::9]
'me'
a[::7]
'm g'
a[::2]
'mcielaig'
a[5:]
'ne learing'
a[::4]
'mili'
a[::8]
'ml'
a="cloud computing"
a[1:7:2]
'lu '
a[2:14:3]
'o mt'
