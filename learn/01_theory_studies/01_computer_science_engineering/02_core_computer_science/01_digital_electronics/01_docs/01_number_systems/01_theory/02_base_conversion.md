<style>

</style>

# Number Systems**

## 1. Introduction**

A **\*\*number system\*\*** is a method of representing numbers using a specific set of symbols and rules.

In Digital Electronics and Computer Science, numbers are commonly represented using different bases:

| Number System | Base | Digits     |

| ------------- | ---: | ---------- |

| Binary        |    2 | `0, 1`     |

| Octal         |    8 | `0–7`      |

| Decimal       |   10 | `0–9`      |

| Hexadecimal   |   16 | `0–9, A–F` |

The **\*\*base\*\*** (or radix) determines the number of distinct symbols available.

**---**

## 2. Positional Number System**

In a positional number system, the value of a digit depends on:

1\. The digit itself

2\. Its position

3\. The base of the number system

For a number:

$$

(d_nd\_{n-1}\ldots d_1d_0.d\_{-1}d\_{-2}\ldots d\_{-m})\_r

$$

its decimal value is:

$$

\sum\_{i=-m}^{n} d_i r^i

$$

where:

\* \\(r\\) = base/radix

\* \\(d_i\\) = digit at position \\(i\\)

### Example**

Convert:

$$

(1011)\_2

$$

to decimal.

$$

\=1(2^3)+0(2^2)+1(2^1)+1(2^0)

$$

$$

\=8+0+2+1

$$

$$

\=\boxed{11}

$$

**---**

# 3. Decimal Number System**

The decimal system has **\*\*base 10\*\***.

It uses ten digits:

```text

0 1 2 3 4 5 6 7 8 9

```

### Example**

Consider:

$$

(572.34)\_{10}

$$

Expanding by positional weights:

$$

5(10^2)+7(10^1)+2(10^0)+3(10^{-1})+4(10^{-2})

$$

$$

\=500+70+2+0.3+0.04

$$

$$

\=\boxed{572.34}

$$

**---**

# 4. Binary Number System**

The binary system has **\*\*base 2\*\***.

It uses only:

```text

0 and 1

```

These are called **\*\*binary digits\*\***, or **\*\*bits\*\***.

### Example**

$$

(110101)\_2

$$

Expanding:

$$

1(2^5)+1(2^4)+0(2^3)+1(2^2)+0(2^1)+1(2^0)

$$

$$

\=32+16+0+4+0+1

$$

$$

\=\boxed{53}

$$

**---**

## 5. Octal Number System**

The octal system has **\*\*base 8\*\***.

It uses:

```text

0 1 2 3 4 5 6 7

```

Each octal digit can be represented using **\*\*3 binary bits\*\***.

| Octal | Binary |

| ----: | -----: |

|     0 |    000 |

|     1 |    001 |

|     2 |    010 |

|     3 |    011 |

|     4 |    100 |

|     5 |    101 |

|     6 |    110 |

|     7 |    111 |

### Example**

$$

(725)\_8

$$

Convert to decimal:

$$

7(8^2)+2(8^1)+5(8^0)

$$

$$

\=448+16+5

$$

$$

\=\boxed{469}

$$

**---**

# 6. Hexadecimal Number System**

The hexadecimal system has **\*\*base 16\*\***.

It uses:

```text

0 1 2 3 4 5 6 7 8 9 A B C D E F

```

where:

| Hex | Decimal |

| --: | ------: |

|   0 |       0 |

|   1 |       1 |

|   2 |       2 |

|   3 |       3 |

|   4 |       4 |

|   5 |       5 |

|   6 |       6 |

|   7 |       7 |

|   8 |       8 |

|   9 |       9 |

|   A |      10 |

|   B |      11 |

|   C |      12 |

|   D |      13 |

|   E |      14 |

|   F |      15 |

Each hexadecimal digit corresponds to **\*\*4 binary bits\*\***.

| Hex | Binary |

| --: | -----: |

|   0 |   0000 |

|   1 |   0001 |

|   2 |   0010 |

|   3 |   0011 |

|   4 |   0100 |

|   5 |   0101 |

|   6 |   0110 |

|   7 |   0111 |

|   8 |   1000 |

|   9 |   1001 |

|   A |   1010 |

|   B |   1011 |

|   C |   1100 |

|   D |   1101 |

|   E |   1110 |

|   F |   1111 |

### Example**

$$

(2AF)\_{16}

$$

Convert to decimal:

$$

2(16^2)+A(16^1)+F(16^0)

$$

Since:

$$

A=10,\quad F=15

$$

we get:

$$

2(256)+10(16)+15

$$

$$

\=512+160+15

$$

$$

\=\boxed{687}

$$

**---**

# 7. Relationship Between Bases**

Important relationships for GATE:

$$

2^3=8

$$

Therefore:

```text

1 octal digit = 3 binary bits

```

And:

$$

2^4=16

$$

Therefore:

```text

1 hexadecimal digit = 4 binary bits

```

This makes binary ↔ octal and binary ↔ hexadecimal conversions particularly easy.

**---**

# 8. Binary Place Values**

For an integer binary number:

```text

2ⁿ ... 2³ 2² 2¹ 2⁰

```

For example:

```text

32 16 8 4 2 1

```

corresponding to:

```text

2⁵ 2⁴ 2³ 2² 2¹ 2⁰

```

For fractional binary numbers:

```text

2⁻¹  2⁻²  2⁻³  2⁻⁴ ...

```

which correspond to:

```text

1/2  1/4  1/8  1/16 ...

```

**---**

# 9. Binary Fractions**

Consider:

$$

(101.101)\_2

$$

Integer part:

$$

1(2^2)+0(2^1)+1(2^0)

$$

$$

\=4+0+1=5

$$

Fractional part:

$$

1(2^{-1})+0(2^{-2})+1(2^{-3})

$$

$$

\=\frac12+0+\frac18

$$

$$

\=0.625

$$

Therefore:

$$

(101.101)\_2=\boxed{5.625\_{10}}

$$

**---**

# 10. Most Significant Bit and Least Significant Bit**

## MSB**

**\*\*MSB = Most Significant Bit\*\***

It is the leftmost bit in a binary representation.

Example:

```text

101101

↑

MSB

```

The MSB has the highest positional weight.

**---**

## LSB**

**\*\*LSB = Least Significant Bit\*\***

It is the rightmost bit.

```text

101101

     ↑

    LSB

```

The LSB has the lowest positional weight.

For an unsigned integer, the LSB represents:

$$

2^0=1

$$

**---**

# 11. Bit and Byte**

A **\*\*bit\*\*** is a binary digit.

```text

1 bit = 0 or 1

```

A group of 8 bits is called a **\*\*byte\*\***.

$$

\boxed{1\ byte=8\ bits}

$$

Therefore:

```text

4 bits  = nibble

8 bits  = byte

16 bits = 2 bytes

32 bits = 4 bytes

64 bits = 8 bytes

```

**---**

# 12. Radix Representation**

A number can be explicitly identified using a subscript.

Examples:

$$

(1010)\_2

$$

$$

(27)\_8

$$

$$

(123)\_ {10}

$$

$$

(2F)\_{16}

$$

The subscript indicates the base.

When the base is obvious, decimal numbers are often written without a subscript.

**---**

# 13. General Base Representation**

For base \\(r\\), valid digits are:

$$

0,1,2,\ldots,r-1

$$

Therefore:

\* Base 2 → digits `0–1`

\* Base 5 → digits `0–4`

\* Base 8 → digits `0–7`

\* Base 10 → digits `0–9`

\* Base 16 → digits `0–15`

### Important**

The digit must always satisfy:

$$

0\leq d\<r

$$

Therefore:

```text

(102)\_2  → invalid

(128)\_8  → invalid

(19)\_10  → valid

(1F)\_16  → valid

```

**---**

# 14. Converting Any Base to Decimal**

Use positional expansion.

For:

$$

(a_na\_{n-1}\ldots a_0)\_r

$$

calculate:

$$

a_nr^n+a\_{n-1}r^{n-1}+\cdots+a_1r+a_0

$$

### Example**

Convert:

$$

(132)\_5

$$

to decimal.

$$

1(5^2)+3(5^1)+2(5^0)

$$

$$

\=25+15+2

$$

$$

\=\boxed{42}

$$

**---**

# 15. Decimal to Binary**

For integer decimal values, repeatedly divide by 2 and record the remainders.

### Example**

Convert:

$$

(25)\_{10}

$$

to binary.

```text

25 ÷ 2 = 12 remainder 1

12 ÷ 2 =  6 remainder 0

 6 ÷ 2 =  3 remainder 0

 3 ÷ 2 =  1 remainder 1

 1 ÷ 2 =  0 remainder 1

```

Read remainders from bottom to top:

```text

11001

```

Therefore:

$$

\boxed{25\_{10}=11001_2}

$$

**---**

# 16. Decimal to Octal**

Repeatedly divide by 8.

### Example**

$$

(83)\_{10}

$$

```text

83 ÷ 8 = 10 remainder 3

10 ÷ 8 =  1 remainder 2

 1 ÷ 8 =  0 remainder 1

```

Reading upward:

$$

\boxed{123_8}

$$

**---**

# 17. Decimal to Hexadecimal**

Repeatedly divide by 16.

### Example**

Convert:

$$

(254)\_{10}

$$

```text

254 ÷ 16 = 15 remainder 14

 15 ÷ 16 =  0 remainder 15

```

Using:

```text

14 = E

15 = F

```

Therefore:

$$

\boxed{FE\_{16}}

$$

**---**

# 18. Binary to Octal**

Group binary digits into groups of **\*\*3\*\***, starting from the binary point.

### Example**

$$

(1101011)\_2

$$

Group from right:

```text

1 | 101 | 011

```

Pad the leftmost group:

```text

001 | 101 | 011

```

Convert each group:

```text

001 = 1

101 = 5

011 = 3

```

Therefore:

$$

\boxed{153_8}

$$

**---**

# 19. Binary to Hexadecimal**

Group binary digits into groups of **\*\*4\*\***.

### Example**

$$

(10110110)\_2

$$

Group:

```text

1011 | 0110

```

Convert:

```text

1011 = B

0110 = 6

```

Therefore:

$$

\boxed{B6\_{16}}

$$

**---**

# 20. Octal to Binary**

Replace every octal digit with its 3-bit equivalent.

### Example**

$$

(572)\_8

$$

```text

5 = 101

7 = 111

2 = 010

```

Therefore:

```text

572₈ = 101111010₂

```

$$

\boxed{572_8=101111010_2}

$$

**---**

# 21. Hexadecimal to Binary**

Replace every hexadecimal digit with its 4-bit equivalent.

### Example**

$$

(3A7)\_{16}

$$

```text

3 = 0011

A = 1010

7 = 0111

```

Therefore:

```text

3A7₁₆ = 0011 1010 0111₂

```

Leading zeros can be removed:

$$

\boxed{1110100111_2}

$$

**---**

# 22. Binary ↔ Octal ↔ Hexadecimal Shortcut**

For GATE, remember:

```text

Binary → Octal

Group 3 bits

Binary → Hexadecimal

Group 4 bits

```

Example:

```text

Binary:

101101111010

Octal:

101 | 101 | 111 | 010

 5     5     7     2

\= 5572₈

```

Hexadecimal:

```text

1011 | 0111 | 1010

 B      7      A

\= B7A₁₆

```

**---**

# 23. Leading Zeros**

Leading zeros do not change the numerical value.

For example:

```text

00101101₂

```

and:

```text

101101₂

```

represent the same numerical value.

However, leading zeros can be important when representing a fixed-width value.

Example:

```text

8-bit representation:

00101101

```

**---**

# 24. Trailing Zeros**

Trailing zeros after the decimal point do not change the numerical value.

For example:

$$

(101.100)\_2=(101.1)\_2

$$

because:

$$

2^{-2}+2^{-3}

$$

etc. must be interpreted according to the actual digits; removing zeros **\*\*after the last non-zero fractional digit\*\*** preserves the value.

**---**

# 25. Important GATE Concepts**

Remember these relationships:

### Powers of 2**

```text

2⁰  = 1

2¹  = 2

2²  = 4

2³  = 8

2⁴  = 16

2⁵  = 32

2⁶  = 64

2⁷  = 128

2⁸  = 256

2¹⁰ = 1024

```

### Powers of 16**

```text

16⁰ = 1

16¹ = 16

16² = 256

16³ = 4096

```

### Powers of 8**

```text

8⁰ = 1

8¹ = 8

8² = 64

8³ = 512

```

**---**

# 26. GATE Quick Facts**

| Concept             | Important Fact |

| ------------------- | -------------- |

| Binary base         | 2              |

| Octal base          | 8              |

| Decimal base        | 10             |

| Hexadecimal base    | 16             |

| Binary digits       | 0, 1           |

| Octal digits        | 0–7            |

| Decimal digits      | 0–9            |

| Hexadecimal digits  | 0–9, A–F       |

| 1 octal digit       | 3 bits         |

| 1 hexadecimal digit | 4 bits         |

| 1 nibble            | 4 bits         |

| 1 byte              | 8 bits         |

| MSB                 | Leftmost bit   |

| LSB                 | Rightmost bit  |

**---**

# 27. Common GATE Mistakes**

### Mistake 1 — Invalid digits**

Do not accept:

```text

(102)\_2

```

because binary allows only `0` and `1`.

**---**

### Mistake 2 — Wrong grouping**

For binary → octal:

```text

3 bits

```

For binary → hexadecimal:

```text

4 bits

```

**---**

### Mistake 3 — Reading division remainders incorrectly**

For decimal → binary/octal/hexadecimal, read the remainders:

```text

bottom → top

```

**---**

### Mistake 4 — Forgetting fractional positional weights**

After the radix point:

```text

r⁻¹, r⁻², r⁻³, ...

```

not:

```text

r¹, r², r³

```

**---**

# 28. Summary**

A number system defines how numerical values are represented using a particular base.

The four most important systems for Digital Electronics are:

```text

Binary       → Base 2

Octal        → Base 8

Decimal      → Base 10

Hexadecimal  → Base 16

```

The most important GATE relationships are:

$$

2^3=8

$$

$$

2^4=16

$$

Therefore:

```text

1 octal digit = 3 binary bits

1 hexadecimal digit = 4 binary bits

```

For GATE CSE, become comfortable with:

1\. Positional representation

2\. Base conversion

3\. Binary fractions

4\. Binary ↔ octal conversion

5\. Binary ↔ hexadecimal conversion

6\. MSB and LSB

7\. Valid/invalid digits

8\. Powers of different bases

9\. Fixed-width binary representation

10\. Fast conversion techniques

**---**

/\* =========================================================

   GATE CSE — Handwritten Notes Style

   Digital Electronics / Number Systems

   ========================================================= \*/

/\* Google Font:

   Add this to your HTML \<head>:

   \<link rel="preconnect" href="https\://fonts.googleapis.com">

   \<link rel="preconnect" href="https\://fonts.gstatic.com" crossorigin>

   \<link href="https\://fonts.googleapis.com/css2?family=Patrick+Hand&family=Kalam\:wght\@300;400;700&display=swap" rel="stylesheet">

\*/

\:root {

    --paper: #fffdf5;

    --ink: #202020;

    --heading: #111111;

    --line: #d9e6f2;

    --margin-line: #efb0b0;

    --code-bg: #f5f2e8;

    --border: #c9c3b5;

    --highlight: #fff2a8;

}

/\* =========================================================

   Page

   ========================================================= \*/

body {

    margin: 0;

    padding: 40px 60px;

    background-color: var(--paper);

    color: var(--ink);

    font-family: "Kalam", "Patrick Hand", "Comic Sans MS", cursive;

    font-size: 19px;

    line-height: 1.75;

    letter-spacing: 0.2px;

}



/\* Notebook paper \*/

body {

    background-image:

        linear-gradient(

            to right,

            transparent 0,

            transparent 74px,

            var(--margin-line) 75px,

            transparent 76px

        ),

        repeating-linear-gradient(

            to bottom,

            transparent 0,

            transparent 38px,

            var(--line) 39px,

            transparent 40px

        );

}



/\* =========================================================

   Main document

   ========================================================= \*/

main,

.markdown-body,

.markdown {

    max-width: 1000px;

    margin: 0 auto;

    padding: 20px 70px 80px 100px;

}



/\* =========================================================

   Headings

   ========================================================= \*/

h1,

h2,

h3,

h4 {

    color: var(--heading);

    font-family: "Kalam", "Patrick Hand", cursive;

    font-weight: 700;

    line-height: 1.3;

    margin-top: 45px;

    margin-bottom: 18px;

}



/\* Main title \*/

h1 {

    font-size: 42px;

    text-align: center;

    margin-top: 20px;

    margin-bottom: 45px;

    border-bottom: 3px solid var(--ink);

    padding-bottom: 12px;

    transform: rotate(-0.4deg);

}



/\* Section \*/

h2 {

    font-size: 31px;

    border-bottom: 2px solid var(--ink);

    display: inline-block;

    padding-right: 25px;

    transform: rotate(-0.5deg);

}



/\* Subsection \*/

h3 {

    font-size: 25px;

    text-decoration: underline;

    text-decoration-thickness: 2px;

}



/\* =========================================================

   Paragraphs

   ========================================================= \*/

p {

    margin: 15px 0;

}



/\* =========================================================

   Bold text

   ========================================================= \*/

strong {

    font-weight: 700;

    text-decoration: underline;

    text-decoration-thickness: 1px;

}



/\* =========================================================

   Lists

   ========================================================= \*/

ul,

ol {

    padding-left: 35px;

    margin-top: 12px;

    margin-bottom: 20px;

}

li {

    margin: 6px 0;

}



/\* =========================================================

   Tables

   ========================================================= \*/

table {

    width: 90%;

    margin: 25px auto;

    border-collapse: collapse;

    font-family: "Kalam", "Patrick Hand", cursive;

    background: rgba(255, 255, 255, 0.35);

}

th,

td {

    border: 2px solid var(--border);

    padding: 8px 14px;

    text-align: left;

}

th {

    font-weight: 700;

    background: rgba(255, 242, 168, 0.55);

    border-bottom: 3px solid var(--ink);

}



/\* =========================================================

   Inline code

   ========================================================= \*/

code {

    font-family: "Courier New", monospace;

    font-size: 0.9em;

    background: rgba(245, 242, 232, 0.9);

    border: 1px solid #d5d0c5;

    border-radius: 4px;

    padding: 2px 6px;

}



/\* =========================================================

   Code blocks

   ========================================================= \*/

pre {

    position: relative;

    margin: 25px 15px;

    padding: 18px 25px;

    background: var(--code-bg);

    border-left: 4px solid var(--ink);

    border-radius: 3px;

    overflow-x: auto;

    box-shadow: 2px 3px 0 rgba(0, 0, 0, 0.08);

    transform: rotate(-0.15deg);

}

pre code {

    background: none;

    border: none;

    padding: 0;

    font-family: "Courier New", monospace;

    font-size: 16px;

    line-height: 1.6;

}



/\* =========================================================

   Mathematics

   ========================================================= \*/

/\*

   Works with MathJax-rendered equations.

\*/

mjx-container {

    font-size: 1.15em !important;

    margin: 18px 0 !important;

}



/\* Display equations \*/

mjx-container[display="true"] {

    padding: 10px 0;

}



/\* =========================================================

   Blockquotes

   ========================================================= \*/

blockquote {

    margin: 25px 20px;

    padding: 12px 25px;

    border-left: 5px solid var(--ink);

    background: rgba(255, 242, 168, 0.35);

    font-style: italic;

    transform: rotate(-0.2deg);

}



/\* =========================================================

   Horizontal rules

   ========================================================= \*/

hr {

    border: none;

    border-top: 2px dashed var(--ink);

    margin: 45px 0;

}



/\* =========================================================

   Highlight important information

   ========================================================= \*/

mark {

    background: var(--highlight);

    padding: 2px 5px;

    border-radius: 3px;

}



/\* =========================================================

   Links

   ========================================================= \*/

a {

    color: var(--ink);

    text-decoration-thickness: 2px;

    text-underline-offset: 3px;

}



/\* =========================================================

   Checkboxes

   ========================================================= \*/

input[type="checkbox"] {

    width: 18px;

    height: 18px;

    vertical-align: middle;

}



/\* =========================================================

   Handwritten emphasis

   ========================================================= \*/

em {

    font-style: italic;

}



/\* =========================================================

   Images / diagrams

   ========================================================= \*/

img {

    max-width: 100%;

    display: block;

    margin: 25px auto;

    border: 1px solid #c9c3b5;

    box-shadow: 3px 4px 0 rgba(0, 0, 0, 0.08);

}



/\* =========================================================

   Mobile

   ========================================================= \*/

@media (max-width: 700px) {

    body {

        padding: 20px 15px;

        font-size: 17px;

        background-image:

            repeating-linear-gradient(

                to bottom,

                transparent 0,

                transparent 36px,

                var(--line) 37px,

                transparent 38px

            );

    }

    main,

    .markdown-body,

    .markdown {

        padding: 15px 20px 50px 35px;

    }

    h1 {

        font-size: 32px;

    }

    h2 {

        font-size: 26px;

    }

    h3 {

        font-size: 22px;

    }

    table {

        width: 100%;

        font-size: 15px;

    }

    th,

    td {

        padding: 6px 8px;

    }

}
