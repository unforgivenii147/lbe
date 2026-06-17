import regex as re

re.DEFAULT_VERSION = re.VERSION1

sentence = "This is a sample string"

bool(re.search(r"is", sentence))

# Subexpression calls

row = "today,2008-03-24,food,2012-08-12,nice,5632"

re.search(r"\d{4}-\d{2}-\d{2}.*\d{4}-\d{2}-\d{2}", row)[0]

re.search(r"(\d{4}-\d{2}-\d{2}).*(?1)", row)[0]

row = "today,2008-03-24,food,2012-08-12,nice,5632"

re.search(r"(?P<date>\d{4}-\d{2}-\d{2}).*(?&date)", row)[0]

# Set the start of matching portion with \K

re.sub(r"\b\w\K\w*\W*", "", "sea eat car rat eel tea")

s = "cat scatter cater scat concatenate catastrophic catapult duplicate"

re.sub(r"(cat.*?){2}\Kcat", r"[\g<0>]", s, count=1)

re.sub(r"(cat.*?){2}\Kcat", r"[\g<0>]", s)

row = "421,cat,2425,42,5,cat,6,6,42,61,6,6,6,6,4"

while (op := re.subn(r"(?<![^,])([^,]++).*\K,\1(?![^,])", "", row))[1]:
    row = op[0]

row

# Variable length lookbehind

s = "pore42 tar3 dare7 care5"

re.findall(r"(?<!tar|dare)\d+", s)

re.findall(r"(?<=\b[pd][a-z]*)\d+", s)

re.sub(r"(?<=\A|,)(?=,|\Z)", "NA", ",1,,,two,3,,,")

re.sub(r"(?<=(cat.*?){2})cat", "X", "cat scatter cater scat", count=1)

bool(re.search(r"(?<!cat.*)dog", "fox,cat,dog,parrot"))

bool(re.search(r"(?<!parrot.*)dog", "fox,cat,dog,parrot"))

bool(re.search(r"at(?<!go.*)par", "fox,cat,dog,parrot"))

bool(re.search(r"at((?!go).)*par", "fox,cat,dog,parrot"))

# \G anchor

record = "123-456-7890 Joe (30-40) years"

re.sub(r"\S", "*", record)

re.sub(r"\A\S", "*", record)

re.sub(r"(?<=\A\S*)\S", "*", record)

re.sub(r"\G\S", "*", record)

re.findall(r"\G\S", record)

record = "123-456-7890 Joe (30-40) years"

re.findall(r"\G\d+-?", record)

re.sub(r"\G(\d+)(-?)", r"(\1)\2", record)

re.findall(r"\G\w(?=\w)", "cat_12 bat_100 kite_42")

re.sub(r"\G\w\K(?=\w)", ":", "cat_12 bat_100 kite_42")

re.sub(r"\G[a-z ]", r"(\g<0>)", "par tar-den hen-food mood")

marks = "Joe 75 88 Mina 89 85 84 John 90"

re.findall(r"(?:Mina|\G) \K\d+", marks)

re.findall(r"(?:Joe|\G) \K\d+", marks)

re.findall(r"(?:John|\G) \K\d+", marks)

passwords = "Rohit:hunter2 Ram:123456 Ranjit:abcdef"

re.sub(r"(?:Ram:\K|\G)\S", "*", passwords)

re.sub(r"(?:Ram:\K|\G(?!\A))\S", "*", passwords)

re.sub(r"(?:Rohit:\K|\G(?!\A))\S", "*", passwords)

# Recursive matching

eqn0 = "a + (b * c) - (d / e)"

re.findall(r"\([^()]++\)", eqn0)

eqn1 = "((f+x)^y-42)*((3-g)^z+2)"

re.findall(r"\([^()]++\)", eqn1)

eqn1 = "((f+x)^y-42)*((3-g)^z+2)"

re.findall(r"\((?:[^()]++|\([^()]++\))++\)", eqn1)

eqn2 = "a + (b) + ((c)) + (((d)))"

re.findall(r"\((?:[^()]++|\([^()]++\))++\)", eqn2)

lvl2 = re.compile(
    r"""
         \(              # literal (
           (?:           # start of non-capturing group
            [^()]++      # non-parentheses characters
            |            # OR
            \([^()]++\)  # level-one RE
           )++           # end of non-capturing group, 1 or more times
         \)              # literal )
         """,
    flags=re.X,
)

lvl2.findall(eqn1)

lvl2.findall(eqn2)

lvln = re.compile(
    r"""
         \(           # literal (
           (?:        # start of non-capturing group
            [^()]++   # non-parentheses characters
            |         # OR
            (?0)      # recursive call
           )++        # end of non-capturing group, 1 or more times
         \)           # literal )
         """,
    flags=re.X,
)

lvln.findall(eqn0)

lvln.findall(eqn1)

lvln.findall(eqn2)

eqn3 = "(3+a) * ((r-2)*(t+2)/6) + 42 * (a(b(c(d(e)))))"

lvln.findall(eqn3)

# Named character sets

re.split(r"[[:digit:]]+", "Sample123string42with777numbers")

re.sub(r"[[:alpha:]]+", ":", "Sample123string42with777numbers")

re.findall(r"[[:word:][:space:]]+", "tea sea-pit sit-lean\tbean")

re.findall(r"[[:^space:]]+", "tea sea-pit sit-lean\tbean")

re.findall(r"(?<![[:punct:]])\b\w+\b(?![[:punct:]])", "tie. ink eat;")

# Set operations

re.findall(r"\b[^aeiou]+\b", "tryst glyph pity why")

re.findall(r"\b[a-z&&[^aeiou]]+\b", "tryst glyph pity why")

re.findall(r"\b[[a-l]~~[g-z]]+\b", "gets eat top sigh")

para = '"Hi", there! How *are* you? All fine here.'

re.sub(r"[[:punct:]--[.!?]]+", "", para)

# Unicode character sets

re.findall(r"\p{L}+", "fox:αλεπού,eagle:αετός")

re.findall(r"\p{Greek}+", "fox:αλεπού,eagle:αετός")

re.findall(r"\p{Word}+", "φοο12,βτ_4;cat")

re.sub(r"\P{L}+", "", "φοο12,βτ_4;cat")

# Skipping matches

words = "tiger imp goat eagle ant important imp2 Cat"

re.sub(r"\b(?:imp|ant)\b(*SKIP)(*F)|\w++", r"(\g<0>)", words)

row = '1,"cat,12",nice,two,"dog,5"'

re.sub(r'"[^"]++"(*SKIP)(*F)|,', "|", row)

# \m and \M word anchors

re.sub(r"\b", ":", "hi log_42 12b")

re.sub(r"\m", ":", "hi log_42 12b")

re.sub(r"\M", ":", "hi log_42 12b")

re.sub(r"\b..\b", r"[\g<0>]", "I have 12, he has 2!")

re.sub(r"\m..\M", r"[\g<0>]", "I have 12, he has 2!")

# Overlapped matches

words = "on vast ever road lane at peak"

re.findall(r"\b\w+ \w+\b", words)

re.findall(r"\b\w+ \w+\b", words, overlapped=True)

re.findall(r"\w{2}", "apple", overlapped=True)

# re.REVERSE flag

words = "par spare lion part cool"

re.sub(r"par", "X", words, count=1)

re.sub(r"par", "X", words, count=1, flags=re.R)

re.findall(r"(?r)\w+", words)

ip = "fig::mango::pineapple::guava::apples::orange"

re.search(r"(?r)::.*?::apple", ip)[0]

ip = "and this book is good and those are okay and that movie is bad"

re.search(r"(?r)th.*?\bis bad", ip)[0]

# \X vs dot metacharacter

[c.encode("unicode_escape") for c in "g̈"]

re.sub(r"a.e", "o", "cag̈ed")

re.sub(r"a..e", "o", "cag̈ed")

re.sub(r"a\Xe", "o", "cag̈ed")

re.sub(r"e\Xa", "i", "nice he\nat")
