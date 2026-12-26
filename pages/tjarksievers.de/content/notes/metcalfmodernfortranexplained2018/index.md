+++
title = "Modern Fortran explained: incorporating Fortran 2018"
url = "/notes/metcalfmodernfortranexplained2018/"
categories = ["Textbooks"]
tags = ["flashcards/fortran"]
date = 2026-12-26
lastmod = 2026-12-26
+++

**Status legend for textbooks:** `unread` → `reading` → `reference`

URL:
Zotero Link: [Metcalf et al. - 2018 - Modern Fortran explained incorporating Fortran 20.pdf](zotero://select/library/items/8B7CBQFZ)

## Summary and high-level thoughts
*My Fortran reference book, worked through chapter by chapter as the basis of [Fortran](../fortran/).*

## Chapters and notes
*Per-chapter notes, worked sections, highlights, and exercises.*

# Chapter 1: Whence Fortran?

## Introduction

Chapters in this book:
- 2-10: Fortran 95 (and Appendices B, C)
- 11-18: Fortran 2003
- 19-20: Fortran 2008
## Fortran's early history

One of the first high-level languages, developed by a team at IBM. After that: dialects of the language developed.

First standardisation by the American Standards Association 1966: Fortran 66. Proliferation of dialects remained a problem: compilers often implemented features essential for large-scale programs, but which were not part of the standard.

New standard in 1978: Fortran 77, included many new features that were based on vendor extensions.
## The drive for the Fortran 90 standard

Over the years: emergence of many other languages which exploited developments in language designs. All of Fortran 77 was included as a subset of this new standard (Fortran 90). Prior standards came from standardising existing practices, Fortran 90 was first and foremost a development of the language, including new features coming from other languages.
## Language evolution

Deprecation of features in the language need a period of notice, in practice at least one revision cycle. Have: a list of deleted features and one of obsolescent features. The obsolescent are often still supported by compilers because of the need for backward compatibility, but should not be used when teaching Fortran and developing new programs.
## After Fortran 90

Fortran 95: After Fortran 90, founding of the High Performance Fortran Forum (HPFF), was set up to define extensions to Fortran to write portable code when using parallel computers. These features were the most significant features in the Fortran 95 standard.

Fortran 2003: Major revision, with a lot of new features and enhancements

Fortran 2008: Most important feature, intended for parallel processing: addition of coarray handling facilities
# Chapter 2: Language elements

## Fortran character set

In Fortran 95: English alphabet, 10 Arabic numerals, underscore and the special characters.

Layers of a Fortran program:
- **Lexical token**
- **Statements**
- **Program units**
- **Program**

Special Characters in Fortran.png

## Tokens

Sequences of alphanumeric characters with one or more meaning, e.g. `999` can be a constant in the mathematical sense, `date` can be a variable holding a calendar date.
The special characters are used to separate the sequences, have meaning like multiplication (`2 * 3`)
Basic significant sequences, called tokens: labels, keywords, names, constants, operators, separators

Separators:
```
/  (  )  (/  /)  ,  =  =>  :  ::  ;  %
```

For example: the sequence  `x*y` contains the three tokens `x`, `y` and `*`.

Blank spaces can be used to improve readability, but not within a character string or within a token, e.g. `x * y` is valid and equivalent to `x*y`, but `d a t e` is not a valid rewriting of `date`

Name, constant or label must be separated from an adjacent keyword, name, constant or label by one or more blanks or by the end of a line, e.g. in

```fortran
real x
rewind 10
30 do k=1,3
```
the blanks are required after `real`, `rewind`, `30` and `do`.
Adjacent keywords must normally be separated, but some pairs like `else if` are not required to be separated, also some keywords like `inout` may be split as `in out`.

Adjacent keywords.png
## Source form

Statements are written on lines, these can be up to 132 characters long.

Comments are made with `!`, extend to the end of the line.
They may contain processor-dependent characters, not limited to the Fortran character set.

If a line is longer than 132 positions, it can be continued in a continuation line.
The *continuation mark* is the `&` character, appended to each line that is followed by a continuation line.

When writing short statements, they can be written on one line, with the *statement separator* `;`:
```fortran
a = 0; b = 0; c = 0
```
Fortran statements can be labelled. The label consists of one to five digits, one must be nonzero:
```fortran
100 continue
```
## Concept of type

Can have the value `10`, assign that to an integer scalar variable `i`.
Both are of type *integer*.

`10`: constant value, `i`: variable, can be assigned to other values

Can write expressions like `i+10`

*Data type*:  set of data values, a means of denoting those values and a set of operations that are allowed on them

E.g. for integer data type: ..., -3, -2, -1, 0, 1, 2, 3, ... between some limits depending on the type of integer and computer system being used.
Such tokens are the *literal constants*, each data type has its own form of expressing them.
Can define named scalar variables (e.g. `i`), which change to any valid value or may be *undefined* (have no predictable value).
Operations are the usual arithmetic operations.
Named constants may be established too, these have values that do not change during execution of the program.

Fortran has 5 five data types: so-called *intrinsic data types*. Of each type, there is a default kind a processor-dependent number of other kinds, which have a non-negative integer value called the *kind type parameter*, for identifying and distinguishing the kind available.
Can define data types based on collections of data of the intrinsic types: *derived data types*.

## Literal constants of intrinsic types

Two classes:
- three numeric types: integer, real and complex
- two non-numeric: character and logical
### Integer literal constants

Default kind: signed or unsigned integer value, e.g. `1, 0, -999, 32767, +10`.
Range of default integers is not specified in the language, but often from $-2^{n-1}$ to $2^{n-1} - 1$.
Can specify kind of integer by assigning kind type parameter (basically determines the range of the integer), more discussion later.
For example, `k6` als constant with appropriate value:
```Fortran
	integer, parameter :: k6 = selected_int_kind(6)
```
and used as
```Fortran
	-123456_k6
	+1_k6
	2_k6
```
`selected_int_kind(6)` is an intrinsic inquiry function call, returns kind parameter value that yields range `-999 999` to `999 999` with the least margin (see later discussion).
### Real literal constants

Default kind: floating-point form of build of some or all of a signed or unsigned integer part, decimal point, fractional part, signed or unsigned exponent part.
One or both of the integer part and fractional part must be present.
Exponent part is either absent or consists of the letter `e` followed by a signed or unsigned integer.
One or both of the decimal point and the exponent part must be present.
Example:
```Fortran
	-10.6e-11
```
Other examples:
```Fortran
	1.
	-0.1
	1e-1
	3.141592653
```
Default kind on many processors conforms to the IEEE standard, giving six decimal digits and an exponent range of `10^-37` to `10^+37`.
Can guarantee desired range and precision with a kind parameter value, for example
```Fortran
	integer, parameter :: long = selected_real_kind(9, 99)
```
gives the constants
```Fortran
	1.7_long
    12.3456789e30_long
```
a precision of at least nine significant decimals and an exponent range of at least `10^-99` and `10^+99`.
### Complex literal constants

Complex literal constant is designated by a pair of literal constants, either integer or real, separated by a comma and enclosed in parentheses.
Examples:
```Fortran
	(1., 3.2)
    (1, .99e-2)
    (1.0, 3.7_8)
```
First constant: real part
Second constant: imaginary part

One of the parts integer: kind of the constant is that of the other part.
Both parts integer: kind of the constant is that of the default real type.
Both parts are real and the same kind: this is the type of the constant.
Both parts are real and of different kind: kind of constants is that of the part with greater decimal precision.
### Character literal constants

Default kind consists of string of characters enclosed in a pair of either apostrophes or quotation marks, for example:
```Fortran
	'Anything goes'
    "Nuts & bolts"
```
Quotation marks in characters constants: either use the other type of delimiter
```Fortran
	'He said "Hello"'
	"This contains an '"
```
or alternatively use a doubled delimiter without any embedded intervening blanks:
```Fortran
	'Isn''t it a nice day'
```
has the value `'Isn't it a nice day'`.
Number of characters in a string is called its length (may be zero).
### Logical literal constants

Default kind has one of two values: `.true` and `.false`.
Non-default logical kinds are useful for storing logical arrays compactly.
### Binary, octal and hexademical constants

A binary, octal, or hexadecimal ('boz') constant is allowed in limited circumstances to provide the bit sequence of a stored integer or real value.
Form:
- letter `b` followed by a binary integer in apostrophes
- letter `o` followed by an octal integer in apostrophes
- letter `z` followed by a hexadecimal integer in apostrophes
For example:
```Fortran
	b'1011'
	o'715'
	z'a2f'
```
Exact representation of a sequence of bits.
## Names

Names consist of between 1 and 63 alphanumeric characters (letters, underscores and numerals), of which the first must be a letter.
There are no reserved words in Fortran.
## Scalar variables of intrinsic type

Have seen five different intrinsic data types. Each of these types have variables too.
Simplest way by which a variable may be declared (to be of a particular type) is by specifying its name in a type declaration statement:
```Fortran
	integer :: i
	real :: a
	complex :: current
	logical :: pravda
	character :: letter
```
Here, all variables have default kind and `letter` has the default length 1.
Explicit requirements can be specified through type parameters:
```Fortran
	integer(kind=4) :: i
	real(kind=long) :: a
	character(len=20, kind=1) :: english_word
	character(len=20, kind=kanji) :: kanji_word
```
## Derived data types

Derived-type definition for a person (with name, age and identification number):
```Fortran
	type person
		character(len=10) :: name
		real :: age
		integer :: id
	end type person
```
Scalar object of such type is called a structure.
To create a structure of that type:
```Fortran
	type(person) :: you
```
Scalar variable `you` is a coomposite object of type `person` containing three separate components.
A variable such as `you` may appear in expressions and assignments involving other variables or constants of the same or different types.
Also, each of the components may be referenced individually using the component selector `%`:
```Fortran
	you%id
```
Which can then be used:
```Fortran
	you%id + 9
```
Derived type with a component of a previously derived type:
```Fortran
	type point
		real :: x, y
	end type point
	type triangle
		type(point) :: a, b, c
	end type triangle
```
## Arrays of intrinsic type

An array consists of a rectangular set of elements, all of the same type and type parameters.
There are many ways to declare array, for now: declaration of arrays of fixed sizes.
Array named `a` of ten real elements:
```Fortran
	real, dimension(10) :: a
```
Successive elements of the whole array `a` are `a(1), a(2), a(3), . . ., a(10)`. The number of elements of an array is called its size. Each array element is a scalar.
Can also declare a lower bound:
```Fortran
	real, dimension(-10:5) :: vector
```
So have a vector of 16 elements `vector(-10), vector(-9), . . ., vector(5)`.
May extend array in more than one dimension, for example:
```Fortran
	real, dimension(5,4) :: b
```
is a two-dimensional array.
```Fortran
	real, dimension(-10:5, -20:-1, 0:15, -15:0, 16, 16, 16) :: grid
```
is an array with seven dimensions.
The number of dimensions of an array is called its rank (scalars have rank 0).
The number of elements along a dimension of an array is know as the extent in that dimension, so `grid` has extents `16, 20, ...`. Sequence of extents is know as the shape, so `grid` has the shape `(16, 20, 16, 16, 16, 16, 16)`.
A derived type may contain an array component, for example
```Fortran
	type triplet
		real :: u
		real, dimension(3) :: du
		real, dimension(3,3) :: d2u
	end type triplet
```
might be used to hold the value of a variable in three dimentions and the values of its first and second derivatives.
Some statement treat elements of an array one by one in a special order, the array element order:
ordering of elements.png
It is obtained by counting most rapidly in the early dimensions.
Reference an individual element of an array by specifying its subscript value. Each subscript may be formed of a scalar integer expression (arithmetic expression whole value is scalar and of type integer). For example:
```Fortran
	a(1)
	a(i*j) ! i and j are of type integer
	a(nint(x+3.)) ! x is of type real
	t%d2u(i+1,j+2) ! t is of derived type triplet
```
where `nint` is an intrinsic function to convert a real value to the nearest integer.
Subarrays (called sections) may be references by specifying a range for or more subscripts. For example:
```Fortran
	a(i:j) ! Rank-one array of size j-i+1
	b(k, 1:n) ! Rank-one array of size n
	c(1:i, 1:j, k) ! Rank-two array with extents i and j
```
An array section is itself an array, but its individual elements must not be accessed through the section designator, i.e. `b(k, 1:n)(l)` cannot be written, it must be expressed as `b(k, l)`.
To define array constant: write a list of elements between either `(/` and `/)` or `[` and `]`.
For example:
```Fortran
	(/ 1, 2, 3, 5, 10 /)
	[1, 2, 3, 4, 5]
```
Can also construct using an expression that depends on an integer variable having values in a range, with an optional stride.
So the following array are the same:
```Fortran
	[1, 2, 3, 4, 5]
	[ (i, i = 1,5) ]
```
```Fortran
	(/2, 4, 6, 8/)
	(/ (i, i = 2,8,2) /)
```
```Fortran
	(/ 1.1, 1.2, 1.3, 1.4, 1.5 /)
	(/ (i*0.1, i=11,15) /)
```
To construct arrays of rank greater than one: use the function `reshape`.
Full description of array constructors later.
### Declaring entities of differing shapes

To declare several entities of the same type but differing shapes:
```Fortran
	integer :: a, b, c(10), d(10), e(8, 7)
```
Can provide default shape for the entities with the `dimension` attribute:
```Fortran
	integer, dimension(10) :: c, d, e(8, 7)
```
### Allocatable objects

Sometimes object is required to be of a certain size that is known only after some data has been read or calculations performed.
Can be implemented using pointers (later discussed), but there are memory management and execution speed advantages in using allocatable objects.
Give array the `allocatable` attribute:
```Fortran
	real, dimension(:, :), allocatable :: a
```
Its rank is specified when it is declared, but the bounds are undefined until an `allocate` statement such as
```Fortran
	allocate (a(n, 0:n+1)) ! n is of type integer, and is defined
```
## Character substrings

Can also build arrays of characters (or any other types):
```Fortran
	character, dimension(80) :: line
```
Is an array called `line` each one character in length, address by `line(i)`.
In this case it is more appropriate to declare
```Fortran
	character(len=80) :: line
```
which declares a scalar data object of 80 characters. Can reference them individually or in groups by using the substring notation:
```Fortran
	line(i:j) ! i and j are of type integer
```
which references all the characters from `i` to `j` in `line`. Colon is used to separate the two substring subscripts (may be any scalar integer expressions). It is obligatory in substring references, so that referencing a single character requires `line(i:i)`.
Default values: if lower is omitted, value 1 is assumed, if the upper one is omitted, value corresponding to character length is assumed.
## Pointers

In program, it can be useful to be able to use a name that can be made to refer to different objects during execution of the program.
Object that can be made to refer to other objects in this way is called a pointer and must be declared with the pointer attribute, for example
```Fortran
	real, pointer :: son
	real, pointer, dimension(:) :: x, y
	real, pointer, dimension(:,:) :: a
```
In the case of array, only the rank (number of dimensions) is declared and the bound (and hence shape) are taken from that of the object to which it points.
Given such an array pointer declaration, the compiler arranges storage for a descriptor that will later hold the address of the actual object (known as the target) and holds, if it is an array, its bounds and strides.
Pointer can also be made to point at nothing
```Fortran
	nullify (son, x, y, a)
```
or given fresh storage by an `allocate` statement such as
```Fortran
	allocate (son, x(10), y(-10:10), a(n, n))
```
In the case of arrays: lower and upper bounds are specified just as for `dimension` attribute, except that any scalar integer expression is permitted. This use of pointers provides a means to access dynamic storage but allocatable arrays provide a better way to do this in cases where the pointing property is not essential.
By default: pointers are initially undefined, this can be avoided by using the declaration:
```Fortran
	real, pointer :: son => null()
```
It is recommended to always do this.
Can construct linked lists using pointers, because components of derived types are permitted to have the pointer attribute, e.g. for holding a sparse vector as a chain of variables:
```Fortran
	type entry
		real :: value
		integer :: index
		type(entry), pointer :: next
	end type entry
```
and then given
```Fortran
	type(entry), pointer :: chain
```
where `chain` is a scalar of this type and holds a chain that is of length two, its entries are `chain%index%` and `chain%next%index`, and `chain%next%next%` will have been nullified.
For more information later.
## Objects and subobjects

Derived type may have components that are arrays:
```Fortran
	type triplet
		real, dimension(3) :: vertex
	end type triplet
```
And arrays may be of derived type as in the example
```Fortran
	type(triplet), dimension(10) :: t
```
A single structure (e.g. `t(2)`) is always regarded as a scalar, but may have a component (e.g. `t(2)%vertex%`) that is an array. Derived types may have components of other derived types.
Ultimate component: subobject obtained by repeated qualification until there are no further components or we reach an allocatable or pointer component.
Object referenced by an unqualified name is called a named object and is not part of a bigger object.
It has subobjects that have designators that consist of the base object followed by one or more qualifiers (e.g. `t(1:7)` and `t(1)%vertex`). Each successive qualifier specifies a part of the base object specifiers by the name or designator that precedes it.
## Exercises

### Exercise 1

 For each of the following assertions, state whether it is true, false, or not determined, according to the Fortran collating sequences:

- `b` is less than `m`
- `8` is less than `2`
- `*` is greater than `T`
- `$` is less than `/`
- `blank` is greater than `A`
- `blank` is less than `6`
#### Solution

- true
- false
- not determined
- not determined
- false
- true
### Exercise 2

Which of the Fortran lines in the code
```Fortran
	x = y
  3 a = b+c ! add
	word = ’string’
	a = 1.0; b = 2.0
	a = 15. ! initialize a; b = 22. ! and b
	song = "Life is just&
		& a bowl of cherries"
	chide = ’Waste not,
		want not!’
  0 c(3:4) = ’up"
```
are correctly written according to the requirements of the Fortran source form? Which ones contain commentary? Which lines are initial lines and which are continuation lines?
#### Solution

- Correct
- Correct, with commentary
- Correct
- Correct
- Incorrect (embedded commentary)
- Correct, initial line
- Correct, continuation
- Incorrect (trailing and missing continuation mark)
- Incorrect (invalid statement label, characters enclosure needs to be the same, either apostrophes or quotation marks)
### Exercise 3

Classify the following literal constants according to the five intrinsic data types of Fortran. Which are not legal literal constants?
```Fortran
	-43
	’word’
	4.39
	1.9-4

	0.0001e+20
	’stuff & nonsense’
	4 9
	(0.,1.)

	(1.e3,2)
	’I can’’t’
	’(4.3e9, 6.2)’
	.true._1

	e5
	’shouldn’ ’t’
	1_2
	"O.K."

	z10
	z’10’
```
#### Solution

- integer
- character
- real
- not legal

- real
- character
- not legal
- complex

- complex
- character
- character
- logical

- not legal
- not legal
- integer
- character

- not legal
- hexadecimal
### Exercise 4

Which of the following names are legal Fortran names?

```Fortran
	name
	name32
	quotient
	123

	a182c3
	no-go
	stop!
	burn_

	no_go
	long__name
```
#### Solution

- legal
- legal
- legal
- not legal

- legal
- not legal
- not legal
- legal

- legal
- legal
### Exercise 5

What are the first, tenth, eleventh, and last elements of the following arrays?
```Fortran
	real, dimension(11) :: a
	real, dimension(0:11) :: b
	real, dimension(-11:0) :: c
	real, dimension(10,10) :: d
	real, dimension(5,9) :: e
	real, dimension(5,0:1,4) :: f
```
Write an array constructor of eleven integer elements.
#### Solution

- ``a(1), a(10), a(11), a(11)``
- ``b(0), a(9), a(10), a(11)``
- ``c(-11), c(-2), c(-1), c(0)``
- ``d(1, 1), d(10, 1), d(d1, 2), d(10, 10)``
- ``e(1, 1), e(5, 2), e(1, 3), e(5, 9)``
- ``f(1, 0, 1), f(5, 1, 1), f(1, 0, 2), f(5, 1, 4)``

Constructor for an array of eleven integer elements:
```Fortran
	(/ (i, i = 1,11) /)
```
### Exercise 6

Given the array declaration
```Fortran
	character(len=10), dimension(0:5,3) :: c
```
which of the following subobject designators are legal?
```Fortran
	c(2,3)
	c(6,2)
	c(0,3)
	c(4,3)(:)
	c(5)(2:3)
	c(5,3)(9)

	c(4:3)(2,1)
	c(5,3)(9:9)
	c(2,1)(4:8)
	c(3,2)(0:9)
	c(5:6)
	c(,)
```
#### Solution

- legal
- not legal
- legal
- legal
- not legal
- not legal

- not legal
- legal
- legal
- not legal
- not legal
- not legal
### Exercise 7

Write derived-type definitions appropriate for:
	1. a vehicle registration;
	2. a circle;
	3. a book (title, author, and number of pages).
Give an example of a derived type constant for each one.
#### Solution

1)
```Fortran
	type vehice_registration
		character, len(3) :: letters
		integer :: digits
	end type vehicle_registration
```
2)
```Fortran
	type circle
		real :: radius
		real, dimension(2) :: centre
	end type circle
```
3)
```Fortran
	type book
		character, len(20) :: title
		character, len(20) :: author
		integer :: no_of_pages
	end type book
```

Examples for derived type constants:
```Fortran
	vehicle_registration('PQR', 123)
	circle(15.1, ( 0., 0. ))
	book('Pilgrim’s Progress', ('John', 'Bunyan' ), 250 )
```

### Exercise 8

Given the declaration for `t`:
```Fortran
	type triplet
		real, dimension(3) :: vertex
	end type triplet

	type(triplet), dimension(10) :: t
```
which of the following objects and subobjects are arrays?

```Fortran
t
t(4)%vertex(1)
t(10)
t(5:6)
t(1)%vertex
t(5:5)
```
#### Solution

- array
- scalar
- scalar
- array
- array
- array (size 1)
### Exercise 9

Write specifications for these entities:

a) an integer variable inside the range $−10^{20}$ to $10^{20}$;
b) a real variable with a minimum of 12 decimal digits of precision and a range of $10^{−100}$ to $10^{100}$;
c) a Kanji character variable on a processor that supports Kanji with `kind=2`.
#### Solution

a)
```Fortran
	integer, parameter :: k20 = selected_int_kind(20)
	integer(kind=k20) :: i
```

b)
```Fortran
	integer, parameter :: long = selected_real_kind(12, 100)
	real(kind=long) :: r
```

c)
```Fortran
	character(len=1, kind=2) :: character
```
# Chapter 3: Expressions and assignments

## Introduction

Last chapter: 'words' of Fortran (constants, keywords, names), this chapter: building of 'phrases' (expressions) and how these get turned into 'sentences' (statements).
Expression is formed from operands and operators, e.g.
- dyadic (binary) operator: `x + y`
- monadic (unary) operator:  `-y`

Type and kind of result determined by type and kind of the operands and do not depend on their value.
Expressions like `operand operator operand operator operand` are evaluated from left to right for operators of equal precedence (exception is `**`, exponentiation).
Can use parentheses to evaluate which subexpressions should be evaluated first, e.g. `operand operator (operand operator operand)`.

## Scalar numeric expressions

Numeric expression: operands one of integer, real and complex and operators are
- `**` exponentiation
- `* /` multiplication, division
- `+ -` addition, subtraction

Integer data: result of any division will be truncated towards the integer value whose magnitude is equal to or just less than the magnitude of the exact result.
Thus: `6/3 = 2`, `8/3 = 2`, `-8/3 = -2`.
Similarly: `2**3 = 8`, `2**(-3)`
Mixed mode expressions are allowed, the weaker (simpler) of the two data types will be coerced into the stronger one.

Types of results of operations.png

Types of exponentiation.png

Precision:
- Both operands integer: kind type parameter of result is that of the operand with greater decimal exponent range
- Both operands real/complex: kind type parameter of result is that of the operand with greater decimal precision
- One operand integer, one real/complex: type parameter of result is that of the real/complex operand

Literal constant in mixed-mode expression is held to its own precision, e.g. given `a` of kind `long`, the expression `a/1.7` is less precise than `a/1.7_long`.
## Defined and undefined variables

Take
```Fortran
real :: speed
```
the variable `speed` has no defined value. Can be defined by
```Fortran
speed = 2.997
```
and then used in expressions, e.g.
```Fortran
speed*0.5
```
For compound objects, all of its subobjects must be defined, so array is only defined when each of its elements are defined.
## Scalar numeric assignment

General form of scalar numeric assignment:
```Fortran
variable = expr
```
where `variable` is a scalar numeric variable and `expr` is a scalar numeric expression.
`expr` will be converted to the type and kind of `variable`, so this assignment can lead to a loss of precision.

## Scalar relational operators

Relational operators in Fortran:
- `<` less than
- `<=` less than or equal
- `==` equal
- `/=` not equal
- `>` greater than
- `>=` greater than or equal

If either or both of the expressions are complex, only `==` and `/=` are available.
Result of the comparison is one of `.true` or `.false`.

## Scalar logical expressions and assignments

Unary operator:
- `.not.` logical negation
Binary operators (in decreasing order of precedence):
- `.and.` logical intersection
- `.or.` logical union
- `.eqv.` and `.neqv.` logical equivalence and non-equivalence

Given logical variables
```Fortran
logical :: i,j,k,l
```
then have valid logical expressions:
```Fortran
.not.j
j .and. k
i .or. l .and. .not.j
( .not.k .and. j .neqv. .not.l) .or. i
```
In third expression: `l .and. .not.j` will be evaluated first, result combined with `i`.

TODO: some things missing
## Scalar character expressions and assignments

Only intrinsic operator for character expressions is concetenation `//`.
```Fortran
	´AB´//´CD´
```
results in the strings `ABCD`.
Operands must have same kind parameter values, but may be character variables, constants or functions. For instance, having `word1` and `word2` containing `LOOP` and `HOLE` respectively,
```Fortran
	word1(4:4)//word2(2:4)
```
results in the string `POLE`.
Length of the results of a concatenation is the sum of the lengths of the operands.
Result of a character expression may be assigned to a character variable of the same kind. Assuming declarations
```Fortran
	character(len=4) :: char1, char2
	character(len=8) :: result
```
may write
```Fortran
	char1 = ’any ’
	char2 = ’book’
	result = char1//char2
```
and `result` now contains the string `any book`.
Two cases:
- if variable on the left hand side is longer than the assigned value, it is filled with blank characters
- if variable on the left hand side is shorter than the assigned value, it is truncated

## Structure constructors

A structure may be constructed from expressions for its components, just as a constant structure may be constructed from constants (see chapter 2).
General form of structure constructor:
```Fortran
	derived-type-spec ( [ component-spec-list ] )
```
with name of derived type `derived-type-spec` and each `component-spec` is
```Fortran
	[ keyword= ] expr
```
or
```Fortran
	[ keyword= ] target
```
where `keyword` is the the name of a component of the type, `expr` is a value for a non-pointer component and `target` is a target for a pointer component.
Simple case: `component-spec`s without `keyword`s and provide values for the components in the order they appear in the type declaration.
E.g. for type
```Fortran
	type char10
		integer :: length
		character(len=10) :: value
	end type char10
```
and variables
```Fortran
	character(len=4) :: char1, char2
```
the following is a value of type `char10`:
```Fortran
	char10(8, char1//char2)
```
If `keywords` are used they must appear after any `component-specs` without keywords but may be in any order. No component may appear more than once. A component may be absent only if it has default initialization.
## Scalar defined operators

There are no operators defined for derived types, these must defined by the programmer. For a binary operator: writing a function with two intent `in` arguments that specifies how the result depend on the operands and an interface block that associates the function with the operator token.
For example, for type representing an interval of numbers:
```Fortran
	type interval
		real :: lower, upper
	end type interval
```
Can define addition by a module containing the procedure
```Fortran
	function add_interval(a,b)
		type(interval) :: add_interval
		type(interval), intent(in) :: a, b
		add_interval%lower = a%lower + b%lower ! Production code would
		add_interval%upper = a%upper + b%upper ! allow for roundoff.
	end function add_interval
```
and the interface block
```Fortran
	interface operator(+)
		module procedure add_interval
	end interface
```
This function would be invoked like
```Fortran
	y + z
```
Operator token may be any of the tokens used for the intrinsic operators or may be a sequence of up to 63 letters, i.e.
```Fortran
	interface operator(.sum.)
```
so then
```Fortran
	y.sum.z
```
If intrinsic token is used, the number of arguments must be the same as for the intrinsic operation, the precedence is as for the operation and a unary minus or plus must follow immediately after another operator. Otherwise, it is of highest precedence for defined unary operators and lowest precedence for defined binary operators, see table 3.4 for the complete set of precedences.
relative precedence of operators.png
Retaining the intrinsic precedences is helpful both to the readability of expression and to the efficiency with which a compiler can interpret them, e.g. if `+` is used for set union and `*` for set intersection, we can interpret the expression
```Fortran
	i*j + k
```
for sets `i`, `j` and `k` without difficulty.
If either of `==` or `.eq` are used, definition applies to both tokens so they are always equivalent (this is true for the other equivalent pairs of relational operators).
A defined unary operator not using an intrinsic token may follow immediately after another operator, i.e.
```Fortran
	y .sum. .inverse. x
```
Can define operators for any types of operands, except where there is an intrinsic operation for the operator and types, so in
```Fortran
	real :: a, b, c
	c = a + b
```
the meaning of the operation is always unambiguous.
## Scalar defined assignments

Assignment of an expression of derived type to a variable of the same type is automatically available and takes place component by component, e.g. for `a` of the type `interval`:
```Fortran
	a = interval(0.0, 1.0)
```
Can redefine assignment or define another assignment with a subroutine with two arguments, the first having intent `out` or intent `inout` and corresponding to the variable and the second having intent `in` and corresponding to the expression
For example, assignment of reals to intervals and vice versa:
```Fortran
	subroutine real_from_interval(a,b)
		real, intent(out) :: a
		type(interval), intent(in) :: b
		a = (b%lower + b%upper)/2
	end subroutine real_from_interval
```
and
```Fortran
	subroutine interval_from_real(a,b)
		type(interval), intent(out) :: a
		real, intent(in) :: b
		a%lower = b
		a%upper = b
	end subroutine interval_from_real
```
and interface block
```Fortran
	interface assignment(=)
		module procedure real_from_interval, interval_from_real
end interface
```
Given this, may write
```Fortran
	type(interval) :: a
	a = 0.0
```
Defined assignment must not redefine the meaning of an intrinsic assignment for intrinsic types, so an assignment between two objects of numeric type, of logical type or of character type with the same kind parameter.
## Array expressions

Unary intrinsic operations may also be applied to an array to produce an array of the same shape and having each element value equal to that of the operation applied to the corresponding element of the operand. Similarly, binary intrinsic operations may be applied to a pair of arrays of the same shape to produce an array of that shape, with each element value equal to that of the operation applied to corresponding elements of the operands. One of the operands of a binary operation may be a scalar, in which case the result is as if the scalar had been broadcast to an array of the same shape as the array operand.

Given
```Fortran
real, dimension(10,20) :: a,b
real, dimension(5)     :: v
```
the following are array expressions:
```Fortran
   a/b          ! Array of shape [10,20], with elements a(i,j)/b(i,j)
   v+1.         ! Array of shape [5], with elements v(i)+1.0
   5/v+a(1:5,5) ! Array of shape [5], with elements 5/v(i)+a(i,5)
   a == b       ! Logical array of shape [10,20], with element (i,j)
                ! .true. if a(i,j) == b(i,j), and .false. otherwise
```
Two array of the same shape: conformable, a scalar is conformable with any array.
Correspondence is by position in the extent and not by subscript value, e.g.
```Fortran
	a(2:9,5:10) + b(1:8,15:20)
```
has element values
```Fortran
	a(i+1,j+4) + b(i,j+14)
```
where `i = 1, 2, . . . , 8, j = 1, 2 , . . . , 6`, as in:
Sum of two array sections.png
Can define operators for e.g. matrix multiplication, further information in chapter 7.
## Array assignment

Can assign an array expression to an array variable of the same shape, then each element of the expression is assigned to the corresponding element of the variable, e.g.
```Fortran
	a = a + 1.0
```
A scalar expression may be assigned to an array, the scalar value is broadcast to all the array elements.
## Pointers in expressions and assignments

Pointer may appear as a variable in expressions and assignments, provided is has a valid association with a target. The target is accessed without any need for an explicit dereferencing symbol, in particular, if both sides of an assignment statement are pointers, data are copied from one target to the other target.
Can also have another sort of assignment: left-hand pointer to point to another target, rather than that its current target acquire fresh data. This is the pointer assignment:
```Fortran
	pointer => target
```
Given the type entry `entry` from earlier
```Fortran
	type entry
		real :: value
		integer :: index
		type(entry), pointer :: next
	end type entry
```
can add a fresh entry at the front. If `first` points to the first entry and `current` is a scalar pointer of type `entry`, the statements
```Fortran
	allocate (current)
	current = entry(new_value, new_index, first)
	first => current
```
allocate a new entry and link it into the top of the chain. The assignment statement has the effect
```Fortran
	current%next => first
```
and establishes the link. The pointer assignment statement gives `first` the new entry as its target without altering the old first entry. The ordinary assignment
```Fortran
	first = current
```
would be incorrect because the target would be copied, destroying the old first old entry corresponding to the component assignments
```Fortran
	first%value = current%value  ! Components of the
	first%index = current%index  ! old first are lost.
	first%next => current%next !
```
In the case where the chain began with length two and consisted of
```Fortran
	first : (1.0, 10, associated)
	first%next : (2.0, 15, null)
```
following the execution of the first sort of statements it would have length three and consist of
```Fortran
	first : (4.0, 16, associated)
	first%next : (1.0, 10, associated)
	first%next%next : (2.0, 15, null)
```
If the target in a pointer is a variable that is not itself a pointer or a subobject of a pointer target, it must have the `target` attribute. For example, the statement
```Fortran
	real, dimension(10), target :: y
```
declares `y` to have the `target` attribute. Any non-pointer subobject of an object with the `target` attribute also has the `target` attribute. The `target` attribute is required for the purpose of code optimization by the compiler. It is very helpful to the compiler to know that a variable that is not a pointer or a target may not be accessed by a pointer target.
The target in a pointer assignment statement may be a subobject of a pointer target. For example, given the declaration
```Fortran
	character(len=80), dimension(:), pointer :: page
```
and an appropiate association, the following are all permitted targets:
```Fortran
	page, page(10), page(2:4), page(2)(3:15)
```
Note that is it sufficient for the pointer to be at any level of component selection. For example, given the declaration
```Fortran
	type(entry) :: node
```
which has a pointer component `next` and an appropriate association, `node%next%value` is a permitted target.
If the target in a pointer assignment statement is itself a pointer target, then a straight-forward copy of the descriptor takes place. If the pointer association status is undefined or disassociated, this state is copied.
If the target is a pointer or a subobject of a pointer target, the new association is with that pointer's target and is not affected by any subsequent changes to its pointer association status.
This is illustrated by the following example. The sequence
```Fortran
	b => c   ! c has the target attribute
	a => b
	nullify (b)
```
will leave `a` still pointing to `c`.
If the `target` is allocatable, it must be allocated.
The type, type parameters and rank of the pointer and target in a pointer assignment statement must each be the same. If the pointer is an array, it takes its shape and bounds from the target. The bounds are as would be returned by the functions `lbound` and `ubound` for the target, which means that an array section or array expression is usually taken to have the value 1 for a lower bound and the extent for the corresponding upper bound.
Fortran is unusual in not requiring a special character for a reference to a pointer target, but requiring one for distinguishing pointer assignment from ordinary assignment. The reason for this choice was the expectation that most engineering and scientific programs will refer to target data far more often than they change targets.
## The nullify statement

Pointer may be explicitly disassociated from its target by executing a `nullify` statement. General form:
```Fortran
	nullify(pointer-object-list)
```
Advantage of nullifying pointers: may be tested by the intrinsic function `associated`.
## Exercises

# Chapter 4: Control constructs

Facilities to control the logical flow through the program statements seen in the last chapter.
**Control construct**: begins with an initial keyword statement, may have intermediate keyword statements, then ends with a matching terminal statement.
Each sequence of statements between keyword statements is called a **block**.
Control constructs may be **nested** (a block may contain another control construct).
## The if construct and statement

`if` construct contains one or more sequences of statements, at most one is executed.
General layout:
Form of the if construct.png

Simples `if` construct:
```Fortran
swap: if (x < y) then
	temp = x
	x=y
	y = temp
end if swap
```
With else block:
```Fortran
if (x < y) then
	x = -x
else
	y = -y
end if
```
Can also add `else if` statement to add a conditional else case.

Shorthand for the simplest constructs:
```Fortran
if (scalar-logical-expr) action-stmt
```
For example:
```Fortran
if (x-y > 0.0) x = 0.0
if (cond .or. p<q .and. r<=1.0) s(i,j) = t(j,i)
```

Can nest constructs:
Nested if.png
## The case construct

Similar to `if` construct, but only one expression is evaluated for testing. Form:
```Fortran
[ name: ] select case (expr)
		  [ case selector [ name ]
				block ] ...
		  end select [ name ]
```
As for `if` construct: leading and trailing statements must either both be unnamed or both bear the same name.
The expression `expr` must be scalar and of type character, logical or integer, and the specified values in each `selector` must be of this type. Simplest form of `selector` is a scalar constant expression in parentheses, such as
```Fortran
	case (1)
```
For character or integer `expr`, can specify a range:
```Fortran
	case (low:high)
```
Example for a case construct:
```Fortran
	select case (number) ! number is of type integer
	case (:-1) ! all values below 0
		n_sign = -1
	case (0) ! only 0
		n_sign = 0
	case (1:) ! all values above 0
		n_sign = 1
	end select
```
General form of `selector`: list of non-overlapping values and ranges, all of the same type as `expr`:
```Fortran
	case (1, 2, 7, 10:17, 23)
```
The form
```Fortran
	case default
```
is equivalent to all the possible values of `expr` that are not included in the other selectors of the construct.

## The do construct

Iterations using `do` construct:
```Fortran
	sum = 0.0
	do i = 1,10 ! i is of type integer
		sum = sum+a(i)
	end do
```
The statement between the `do` and `end do` statement shall be executed ten times. For each iteration there is an associated value of the index `i`.
Can do more general form, e.g. to sum the fourth to ninth elements:
```Fortran
	do i = 4, 9
```
Can also sum the odd elements:
```Fortran
	do i = 1, 9, 2
```
Can use this with every integer expression:
```Fortran
	do i = j+4, m, -k(j)**2
```
Full form of the `do` control clause:
```Fortran
	[ name: ] do [, ] variable= expr1, expr2 [, expr3 ]
		block
	end do [ name ]
```
Can create an endless loop via
```Fortran
	[ name: ] do
```
which can be exited via
```Fortran
	exit [ name ]
```
Related: `cycle` statement
```Fortran
	cycle[name]
```
which transfers control to the `end do` statement of the corresponding construct (so "jumps" ahead through the rest of loop statements, but does not exit it).
Value of the `do` construct index is incremented at the end of every loop iteration.
Can nest `do` and other statements, but the constructs must always be completely contained in the block, e.g. for matrix multiplication
```Fortran
	do i = 1, n
		do j = 1, m
			a(i,j) = 0.0
			do l = 1, k
				a(i,j) = a(i,j) + b(i,l)*c(l,j)
			end do
		end do
	end do
```
## Exit from nearly any construct

Can use the `exit` statement to complete the execution of any construct, for example `if` constructs:
```Fortran
	adding_to_set: if (add_x_to_set) then
		find_position: do i=1, size(set)
			if (x==set(i)) exit adding_to_set
			if (x>set(i)) exit find_position

		end do find_position
		set = [set(:i-1), x, set(i:)] !set is reallocated (see Section 6.7)
	end if adding_to_set
```
By default, an `exit` statement without a construct name exits the innermost `do` construct.
## The go to statement

Can branch to another statement via
```Fortran
	go to label
```
for example
```Fortran
	x = y + 3.0
	go to 4
	3 x = x + 2.0
	4 z = x + y
```
It is very difficult to understand code with a lot of branches, so it is generally recommended to use very sparingly or not at all.

###

## Exercises

### Exercise 1

Write a program which
	a) defines an array to have 100 elements;
	b) assigns to the elements the values 1, 2, 3, . . . , 100;
	c) reads two integer values in the range 1 to 100;
	d) reverses the order of the elements of the array in the range specified by the two values.
#### Solution

### Exercise 2

The first two terms of the Fibonacci series are both 1, and all subsequent terms are defined as the

sum of the preceding two terms. Write a program which reads an integer value limit and which

computes and prints the values of the first limit terms of the series.

# Chapter 5: Program units and procedures

Can split up programs into different **program units**, should be able to compile and test them in isolation.
Each program must contain one **main program**. Normally it contains calls to other programs, called **subprograms**. A subprogram defines of a **function** or **subroutine**.
- Function: returns a single object and does not alter the values of its arguments (-> function in the mathematical sense)
- Subroutine:
Together called **procedures**.

Various kinds of subprograms:
- Program units in its own right: **external subprograms** that define **external procedure**
- Subprogram that is a member of a collection in a program unit called a **module**: **module subprogram** that defines a **module procedure**
- Subprogram may be placed inside a module subprogram, an external subprogram or a main program: **internal subprogram** that defines an **internal procedure**

Module may contain data definitions, derived-type definitions, interface blocks and namelist groups

Subprograms.png
## Main program

Form of the main program:
```Fortran
[ program program-name ]
	[ specification-stmts ]
	[ executable-stmts ]
[ contains
	[ internal-subprogram ] ... ]
end [ program [ program-name ] ]
```

Everything in square brackets is optional, so the only non-optional statement is `end`. It signals the compiler that it has reached the end of the program unit and when executed causes the program to stop. It is recommended to use the full form with `program-name`. `program-name` can be any valid Fortran name.
A program then looks like this:
```Fortran
program test
	print *, 'Hello world!'
end program test
```

Specification statements define the environment for the executable statements. So far:
- type declaration statement (`integer`, `real`, `complex`, `logical character` and `type(type-name)`) specifying the type and other properties of the entities that it lists
- type definition block, bounded by `type type-name` and `end type` statements
Will meet other specification statements in this and the next two chapters.
Executable statements are the actions to be performed. So far:
- assignment statement
- pointer assignment statement
- `if` statement and construct
- `do` and `case` constructs
- `go to` statement
- `read` and `print` statements
The `contains` statement separates internal subprograms from the body of the main program.
## External subprograms

External subprograms have a very similar form like that of a main program:
```Fortran
subroutine-stmt
	[ specification-stmts ] [ executable-stmts ]
[ contains
	[ internal-subprogram ] ... ]
end [ subroutine [ subroutine-name ] ]
```
or
```Fortran
function-stmt
	[ specification-stmts ] [ executable-stmts ]
[ contains
	[ internal-subprogram ] ... ]
end [ function [ function-name ] ]
```
The `contains` statement plays exactly the same role as in the main program. Here it is also recommended to use the full form of the `end` statement.
Simplest form, a subroutine without any arguments:
```Fortran
subroutine subroutine-name
```
Get called like
```Fortran
program game     ! Main program to control a card game
   call shuffle  ! First shuffle the cards.
   call deal     ! Now deal them.
   call play     ! Play the game.
   call display  ! Display the result.
end program game ! Cease execution.
```
## Modules

Module provides a means of packaging global data, derived types and their associated operations, subprograms, interface blocks and namelist groups.
Parts that are associated with the internal working and are of no interest to the user may be made invisible to the user, so the internal design can be altered without the need to alter the program that uses it.
```Fortran
	module module-name
		[ specification-stmts ]
	[ contains
		[ module-subprogram ] ... ]
	end [ module [ module-name ] ]
```
Simples form: body consists only of data specifications
```Fortran
	module state
		integer, dimension(52) :: cards
	end module state
```
which can hold the state of play of the card game from earlier. It is accessed by the statement
```Fortran
	use state
```
appearing at the beginnings of the main program `game` and subprograms `shuffle`, `deal`, `play`, and `display`. The array `cards` is set by `shuffle` to contain the integer values 1 to 52 in a random order, where each integer value corresponds to a predefined playing card.
Another example: definition of the value of the kind type parameters that might be required throughout a program. Can be placed in a module wherever they are required.
For example:
```Fortran
module numeric_kinds
	! named constants for 4, 2, and 1 byte integers:
	integer, parameter :: &
		i4b = selected_int_kind(9), &
		i2b = selected_int_kind(4), &
		i1b = selected_int_kind(2)
	! and for single, double and quadruple precision reals:
	integer, parameter :: &
		sp = kind(1.0), &
		dp = selected_real_kind(2*precision(1.0_sp)), &
		qp = selected_real_kind(2*precision(1.0_dp))
end module numeric_kinds
```
One role for modules: definitions of types and their associated operators, e.g. the type `interval` from interval, for example with the definition
interval arithmetic module.png
we can use
```Fortran
	use interval_arithmetic
```

## Internal subprograms

Internal subprograms may be defined inside main programs and external subprograms within module subprograms. Have the form
```Fortran
	subroutine-stmt
		[ specification-stmts ]
		[ executable-stmts ]
	end [ subroutine [ subroutine-name ] ]
```
or
```Fortran
	function-stmt
		[ specification-stmts ]
		[ executable-stmts ]
	end [ function [ function-name ] ]
```
so they have the same form as a module subprogram, except that they may not contain further internal subprograms.
Internal subprograms has access to all of the hosts entities, including calling other internal subprograms.
## Arguments of procedures

Procedures can take arguments, so for example taking the cards as an arguments to the subroutines:
```Fortran
 program game   ! Main program to control a card game
      integer, dimension(52) :: cards
      call shuffle(cards)        ! First shuffle the cards.
      call deal(cards)           ! Now deal them.
      call play(cards)           ! Play the game.
      call display(cards)        ! Display the result.
end program game                 ! Cease execution
```
Each subroutines receives `cards` as a dummy argument, e.g. `shuffle` has the form:
```Fortran
subroutine shuffle(cards)
	! Subroutine that places the values 1 to 52 in cards ! in random order.
	integer, dimension(52) :: cards
	! Statements that fill cards
	...
end subroutine shuffle   ! Return to caller.
```
Can imagine extension of `shuffle` subroutines that takes a limit to the number of cards that should be shuffled:
```Fortran
call shuffle(3*4, cards(1:12))
```
with
```Fortran
subroutine shuffle(ncards, cards)
	integer                    :: ncards, icard
    integer, dimension(ncards) :: cards
    do icard = 1, ncards
	    ...
	    cards(icard) = ...
	end do
end subroutine shuffle
```
Each dummy argument of the called procedure must agree with the corresponding actual argument in type, type parameters and shape. However, names do not have to be the same, for instance might have two decks with:
```Fortran
	program game
		integer, dimension(52) :: acards, bcards
		call shuffle(acards) ! First shuffle the a deck.
		call shuffle(bcards) ! Next shuffle the b deck.
		...
	end program game
```
Important point: subprograms can be written independently of one another, association of dummy arguments with the actual arguments occuring each the call is executed (called argument association).
## Assumed-shape arrays

Can take shape of dummy argument arrays to be that of the actual argument. This is called assumed-shape arrays.
E.g. if actual array is
```Fortran
	real, dimension(0:10, 0:20) :: a
```
and the dummy arrays is
```Fortran
	real, dimension(:, :) :: da
```
Then `a(i, j)` corresponds to `da(i+1, j+1)`. Need to declare lower bound to get natural correspondence:
```Fortran
	real, dimension(0:, 0:) :: da
```
## Pointer arguments

A dummy argument is permitted to have the attribute `pointer`.
## Argument intent

Can specify if a dummy argument is used for passing information out or in from a procedure, e.g.
```Fortran
	subroutine shuffle(ncards, cards)
		integer, intent(in) :: ncards
		integer, intent(out), dimension(ncards) :: cards
```
or can specify `inout`.
For input/output arguments, intent `inout` may be specified.
If specified with intent `in`, it or any part of it must not be redefined by the procedure (e.g. by appearing on the left-hand side of an assigment or by being passed to a procedure that redefines it)
# Chapter 6: Allocation of data

## The allocatable attribute

Can mark an object as to be filled later. The rank is specified when its declared, but the bounds are undefined, until it is allocated using the `allocate` statement.
This is used for filling data with data read from input:
allocatable array in a module.png
When an allocatable object `a` is no longer needed, may be deallocated by execution of
```Fortran
	deallocate (a)
```
Errors: allocate an allocatable array that is already allocated or deallocate an allocatable array that is unallocated (can check via `allocated` intrinsic function).
## Deferred type parameters

Can define type parameter to have no defined value until it is given one by allocation or pointer assignment:
```Fortran
	character(len=:), pointer :: varchar
```
For intrinsic types: only `len`, but can have derived types with other deferred type parameters.
Example:
```Fortran
	character(:), pointer :: varchar
	character(100), target :: name
	character(200), target :: address
	.
	.
	.
	varchar => name
	.
	.
	.
	varchar => address
```
The character length of `varchar` after each pointer assignment is the same as that of its target: 100 after the first pointer assignment, 200 after the second.
## Allocatable scalars

The `allocatable` attribute may also be applied to scalar variables and components. Particularly useful combined with deferred type parameters, for example
```Fortran
	character(:), allocatable :: chdata
	integer :: unit, reclen
	.
	.
	.
	read *, reclen
	allocate (character(reclen) :: chdata)
	read *, chdata
```
where `reclen` allows the length of `character` to be specified at run time.
## The allocate statement

The general form of the `allocate` statement:
```Fortran
	allocate ( [ type-spec :: ] allocation-list [, alloc-spec ] ... )
```
where `allocation-list` is a list of allocations of the form
```Fortran
	allocate-object [( array-bounds-list )]
```
each `array-bound` has the form
```Fortran
	[ lower-bound: ] upper-bound
```
and `alloc-spec` is one of
```Fortran
	errmsg=erm
	mold=expr
	source=expr
	stat=stat
```
where no specifier may appear more than once.
## The deallocate statement

When allocatable object or pointer target is no longer needed, storage may be recovered by using `deallocate` statement:
```Fortran
	deallocate ( allocate-object-list [,stat=stat] [, errmsg=erm ] )
```
## Automatic reallocation

Can automatically reallocate arrays, which simplifies use of array functions which return a variable-sized result (such as the intrinsic functions `pack` and `unpack`.

# Chapter 7: Array features

## Zero-sized arrays

Fortran arrays can have zero size. Situations like this have a natural requirement for allowing zero-sized arrays:
do loop with zero-sized arrays.png

# Chapter 8: Specification statements

Specification statements tell the compiler about the entities involved in the program. Already had the `interface` and `external` statement in chapter 5, most of the remaining will be explained here (except the `intrinsic` statement, which is topic in chapter 9).
## Implicit typing

Some variable names get a default type assigned: entities whose name begin with `i`, `j`, ..., `n` are of type default integer, entities whose name begin with `a`, `b`, ..., `h` or `o`, `p`, ..., `z` are of type default real.
Implicit typing can lead to program errors, i.e. when misspelling a variable name, so it is recommended to avoid implicit typing. This can be done via the statement
```Fortran
	implicit none
```
## Named constants

# Chapter 9: Intrinsic procedures and modules

For scientific applications: requirement to implement most frequently mathematical functions to be provided as part of the language.

# Chapter 10: Data transfer

Fortran has a rich set of facilities for I/O.

## Number conversion

# Chapter 14: Procedure pointers

# Chapter 15: Object-oriented programming

# Chapter 16: Submodules

# Chapter 17: Coarrays

# Chapter 18: Floating-point exception handling

## Chapters still to read
*What is missing: chapters not started, sections left as stubs, TODOs.*

- [ ] Chapter 3: `TODO: some things missing` (scalar logical expressions)
- [ ] Chapter 7: Array features (partially worked)
- [ ] Chapter 8: Specification statements (partially worked)
- [ ] Chapter 9: Intrinsic procedures and modules (partially worked)
- [ ] Chapter 10: Data transfer (partially worked)
- [ ] Chapters 11-13: not started
- [ ] Chapters 14-18: headings only, no notes yet
- [ ] Chapters 19-20: Fortran 2008, not started
- [ ] Appendices B, C

## Questions

## Why I use this book
*Which topic notes build on it, which chapters matter for them.*

- Basis of [Fortran](../fortran/): worked through chapter by chapter, with exercises and solutions

## Related topics
- [Fortran](../fortran/)
- [Useful SLURM commands](../useful-slurm-commands/): Fortran codes run on HPC clusters

## Flashcards
*Seeded from my chapter notes and exercise solutions; picked up by the Spaced Repetition plugin (note tagged `flashcards/fortran`).*

How long may a Fortran line be, and how do you continue it?::Up to 132 characters; each line followed by a continuation line gets the continuation mark `&` appended.

How do you write comments and put several statements on one line?::Comments with `!` (to end of line, may contain any characters); several statements with the statement separator `;`.

What are the five intrinsic data types?::Three numeric (integer, real, complex) and two non-numeric (character, logical).

What are the three parts of a data type?::A set of data values, a means of denoting those values, and the set of operations allowed on them.

How do you select an integer kind with range at least 6 decimal digits?::With the intrinsic inquiry function `selected_int_kind(6)` as a named constant, then used as kind suffix on constants, e.g. `-123456_k6`.

How do you select a real kind with 9 significant decimals and exponent range 99?::With `selected_real_kind(9, 99)`, then suffix constants with the kind, e.g. `1.7_long`.

What are the rules for legal Fortran names?::1 to 63 alphanumeric characters (letters, underscores, numerals), the first must be a letter; there are no reserved words.

What are boz constants?::Binary, octal or hexadecimal constants (`b'1011'`, `o'715'`, `z'a2f'`) giving the bit sequence of a stored value, allowed only in limited circumstances.

How do you write a complex literal constant?::A pair of literal constants (integer or real) separated by a comma, in parentheses: real part first, then imaginary part.

How do you embed a quote character in a character string?::Use the other delimiter (`'He said "Hello"'`), or double the delimiter without intervening blanks (`'Isn''t it a nice day'`).

How do you reference a component of a derived type?::With the component selector `%`, e.g. `you%id`; components may chain, e.g. `chain%next%index`.

Define rank, extent and shape of an array.::Rank: number of dimensions (scalars have rank 0); extent: number of elements along a dimension; shape: the sequence of extents.

What is the array element order?::Obtained by counting most rapidly in the early (first) dimensions.

What is an array section, and why can't you subscript it?::A subarray referenced by subscript ranges, e.g. `a(i:j)`; it is itself an array, but its elements must be referenced directly (`b(k,l)`, not `b(k,1:n)(l)`).

What is known about an allocatable array at declaration?::Its rank is declared, but its bounds are undefined until an `allocate` statement is executed.

What is the recommended pointer declaration?::Initialize the pointer to null in the declaration with `=> null()`, otherwise pointers start undefined.

How can pointers build linked lists?::Components of derived types may have the pointer attribute, e.g. a `next` component of type `entry` chaining to the next entry.

What is the result of integer division `8/3` and `-8/3`?::`2` and `-2`: truncation towards the integer whose magnitude equals or is just below the exact result.

What kind does the result of a mixed-mode expression have?::The weaker type is coerced into the stronger; the kind type parameter comes from the real/complex operand (or, for same-type operands, from the one with greater precision or range).

Why is `a/1.7` less precise than `a/1.7_long`?::A literal constant in a mixed-mode expression is held to its own precision, here the default kind instead of `long`.

What is the only intrinsic character operator?::Concatenation `//`; the result length is the sum of the operand lengths.

What happens when assigning a character expression to a longer or shorter variable?::Longer variable: padded with blanks; shorter: truncated.

Which logical operators exist, in decreasing precedence?::`.not.`, `.and.`, `.or.`, then `.eqv.` and `.neqv.`.

Which relational operators exist for complex operands?::Only `==` and `/=`.

How do you define an operator for a derived type?::Write a function with the operands as arguments and associate it with the operator token in an `interface operator(...)` block; the token may be intrinsic or a sequence of up to 63 letters.

What is the difference between `p => target` and `p = target` for a pointer `p`?::Pointer assignment makes `p` point at the target (shape and bounds come from it); ordinary assignment copies data between the current targets.

Why does the `target` attribute exist?::For code optimization: the compiler then knows a variable that is neither pointer nor target cannot be accessed through a pointer.

Given `b => c`, then `a => b`, then `nullify(b)`: where does `a` point?::Still at `c`: the pointer assignment copies the association with the target, later changes to `b` do not affect `a`.

What do `exit` and `cycle` do inside a `do` construct?::`exit` completes the construct entirely (and can leave any named construct); `cycle` jumps to the `end do`, skipping the rest of the current iteration but continuing the loop.

What can a `case` selector contain, and which types may `select case` test?::A list of non-overlapping values and ranges of the same scalar type (character, logical or integer), e.g. `case (1, 2, 7, 10:17, 23)`, plus `case default` for the rest.

What is the difference between a function and a subroutine?::A function returns a single object and does not alter its arguments; a subroutine is invoked with `call` and passes results through its arguments.

What are the three kinds of subprograms?::External subprograms (program units in their own right), module subprograms (in a module) and internal subprograms (inside a host unit).

Why is `implicit none` recommended?::Otherwise names beginning with i to n default to integer and the rest to real, so a misspelled name silently becomes a new variable of the wrong type.

How do assumed-shape array arguments work?::The dummy (`dimension(:,:)`) takes the shape of the actual argument; declare lower bounds like `dimension(0:,0:)` for a natural subscript correspondence.

What do the three argument intents mean?::`in`: the dummy must not be redefined by the procedure; `out`: for passing data out; `inout`: both directions.

## References
-
