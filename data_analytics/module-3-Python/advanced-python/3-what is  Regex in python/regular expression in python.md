# regular expression in python ? 
1. regEx is used to search, validate , extract , and modify text based on specific patterns

2. Python provides the built-in **re** module to work with regEx

3. in python reEx simplify text-processing operations by allowing us to define patterns 

4. reEx are provides re module for working with regEx it contains some functions for

   - searching 
   - matching 
   - extracting 
   - spliting
   - replacing  
text in regEx.


# match character used in regEx 

|    metacharacter    |    description                                           |
|----------------------|----------------------------------------------------------|
|    .                 |match any character except a newline default              |
|    ^                 |matches the beginning of a string or line                 |
|    $                 |matches the end of a string or line                 |
|    *                 |matches the zero or more occurence                 |
|    +                 |matches the one or more occurences                 |
|    ?                 |matches the zero or one occurences                 |
|    {}                |specifies the number of occurences                 |
|    []                |define a character class                 |
|    ()                |groups expression and captures matched text                   |
|    space ""          |escapes a metacharacter or introduces a special sequence class                 |



# character class :

1. match with small case or uppercase or numeric word its is matched from character class

|    character class          |  Descriptions                                        |
|---------------------------- |------------------------------------------------------|
|  [abc]                      | matches a,b or c                                     |
|  [a-z]                      | matches any lower case in english letter             |
|  [A-Z]                      | matches any upper case in english letter             |
|  [0-9]                      | matches any digits             |
|  [a-zA-Z]                   | matches any lower | upper case in english letter     |
|  [^0-9]                     | matches any character except ascii digits    |