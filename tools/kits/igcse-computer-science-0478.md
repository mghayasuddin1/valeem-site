## Exam guide

| Paper | Time | Marks |
| --- | --- | --- |
| Paper 1: Computer Systems | 1 hour 45 minutes | 75 marks, 50% |
| Paper 2: Algorithms, Programming and Logic | 1 hour 45 minutes | 75 marks, 50% |

- **No calculators:** practise binary, hexadecimal and file-size sums by hand.
- **Pace:** 75 marks in 105 minutes on each paper, so almost a minute and a half a mark.
- **Paper 2:** the last question is a 15-mark scenario. Leave at least 20 minutes for it.
- **Pseudocode only:** in Paper 2, answers in Python, Visual Basic or Java get no marks, except in the 15-mark scenario question. Write pseudocode everywhere else.
- **Precision:** write x > y, not “x is greater than y”, in an algorithm.
- **In this kit:** semicolons separate lines of pseudocode.

Every candidate takes both papers. All questions are compulsory, calculators are not allowed, and grades run from A* to G with no tiers. This applies to exams in 2026, 2027 and 2028. Source: [Cambridge 0478 syllabus, 2026 to 2028](https://www.cambridgeinternational.org/Images/697167-2026-2028-syllabus.pdf), checked 2 January 2027.

## Syllabus checklist

### 1 Data representation

- [ ] Binary, denary and hexadecimal (1.1)
- [ ] Binary addition, overflow, shifts and two’s complement (1.1)
- [ ] Text, sound and images (1.2)
- [ ] Units of storage and file sizes (1.3)
- [ ] Lossy and lossless compression (1.3)

### 2 Data transmission and the internet

- [ ] Packets and packet switching (2.1)
- [ ] Serial, parallel, simplex and duplex, and USB (2.1)
- [ ] Error checks and encryption (2.2 and 2.3)
- [ ] The internet, the world wide web, URLs and DNS (5.1)
- [ ] Digital currency and cyber security (5.2 and 5.3)

### 3 Hardware

- [ ] CPU, registers and the fetch–decode–execute cycle (3.1)
- [ ] Cores, cache and clock speed (3.1)
- [ ] Input and output devices, and sensors (3.2)
- [ ] Primary, secondary, virtual and cloud storage (3.3)
- [ ] Network hardware (3.4)

### 4 Software and emerging technologies

- [ ] System and application software (4.1)
- [ ] Operating systems and interrupts (4.1)
- [ ] High-level and low-level languages, and translators (4.2)
- [ ] Automated systems and robotics (6.1 and 6.2)
- [ ] Artificial intelligence (6.3)

### 5 Algorithm design

- [ ] Program development life cycle and decomposition (7)
- [ ] Structure diagrams, flowcharts and pseudocode (7)
- [ ] Searching, sorting, totalling and counting (7)
- [ ] Validation, verification and test data (7)
- [ ] Trace tables and finding errors (7)

### 6 Programming

- [ ] Variables, constants and data types (8.1)
- [ ] Sequence, selection and iteration (8.1)
- [ ] Operators and string handling (8.1)
- [ ] Procedures, functions and library routines (8.1)
- [ ] Maintainable programs (8.1)

### 7 Arrays, files and databases

- [ ] One- and two-dimensional arrays (8.2)
- [ ] File handling (8.3)
- [ ] Fields, records, data types and primary keys (9)
- [ ] SQL queries (9)

### 8 Boolean logic

- [ ] Symbols and functions of NOT, AND, OR, NAND, NOR and XOR (10)
- [ ] Truth tables (10)
- [ ] Logic expressions and circuits with up to three inputs (10)

## Smart notes

### 1 Data representation

- Each place in a binary number is worth twice the one to its right: 128, 64, 32, 16, 8, 4, 2, 1.
- One hexadecimal digit stands for four bits. A = 10 and F = 15.
- An 8-bit register holds 0 to 255. A bigger answer causes an overflow error.
- In two’s complement the left-most bit of 8 is worth −128.
- Image size in bits = width × height × colour depth. Sound size = sample rate × resolution × seconds.
- 1 KiB = 1024 bytes and 1 MiB = 1024 KiB.

**Worked example.** −45 in 8-bit two’s complement. +45 is 00101101. Invert to get 11010010, then add 1: 11010011. Check: −128 + 64 + 16 + 2 + 1 = −45.

**Mistakes to avoid:** forgetting to divide by 8 to change bits to bytes; saying that lossy files can be changed back to the original.

### 2 Data transmission and the internet

- A packet has a header, a payload and a trailer. The header holds the destination address, the packet number and the originator’s address.
- In packet switching, packets may take different routes and are put back in order at the end.
- Parity, checksum and echo checks find errors in transmission. A check digit finds errors in data entry.
- Symmetric encryption uses one key. Asymmetric uses a public key to encrypt and a private key to decrypt.
- The internet is the infrastructure. The world wide web is the collection of web pages reached through it.
- Phishing uses fake messages. Pharming uses malicious code to send you to a fake site.

**Worked example.** Even parity. The data 1011001 has four 1s, which is already even, so the parity bit is 0 and the byte sent is 01011001. If one bit flips on the way, the count becomes odd and the error is found.

**Mistakes to avoid:** saying that a parity check finds every error, when two flipped bits cancel out; calling HTTPS a virus checker.

### 3 Hardware

- Fetch: the address goes from the PC to the MAR, and the instruction comes from RAM to the MDR, then to the CIR.
- The ALU does arithmetic and logic. The CU sends control signals. Registers are very small and very fast stores.
- More cores, more cache or a higher clock speed can improve performance.
- RAM is volatile and holds data in use now. ROM is non-volatile and holds start-up instructions.
- Magnetic storage uses platters and read/write heads. Optical uses lasers. Solid-state uses transistors and has no moving parts.
- A MAC address is fixed to the device by its maker. An IP address is given by a network and can change.

**Worked example.** A greenhouse uses a temperature sensor. Its readings go to the microprocessor, which compares each with a stored value. If it is too hot, a signal opens the window. Then it repeats.

**Mistakes to avoid:** saying that the sensor decides to open the window; calling cache part of the hard drive.

### 4 Software and emerging technologies

- The operating system manages files, memory, peripherals, users and multitasking, and gives an interface.
- Applications run on the operating system, which runs on firmware, which runs on hardware.
- A compiler translates the whole program at once and makes an executable file. An interpreter translates and runs it line by line.
- An IDE has an editor, a run-time environment, a translator, error diagnostics, auto-completion and auto-correction.
- An expert system has a knowledge base, a rule base, an inference engine and an interface.
- Machine learning lets a program adapt its own processes or data.

**Worked example.** A printer runs out of paper. It sends an interrupt. The operating system finishes the current instruction, saves what it was doing, runs the interrupt service routine to show a message, then returns to its work.

**Mistakes to avoid:** calling a web browser system software; saying that compilers find all errors, when they cannot find logic errors.

### 5 Algorithm design

- Life cycle: analysis, design, coding, testing.
- A flowchart uses an oval-ended box for start and stop, a parallelogram for input and output, a rectangle for processes and a diamond for decisions.
- Linear search checks each item in turn. Bubble sort compares neighbours and swaps them if they are in the wrong order.
- Validation checks that data is sensible. Verification checks that data was copied correctly.
- For a range of 1 to 100: normal 50, abnormal 200 or “ten”, extreme 1 and 100, boundary 0 and 1 or 100 and 101.

**Worked example.** Bubble sort 7, 3, 9, 4. First pass: 3, 7, 9, 4, then 3, 7, 4, 9. Second pass: 3, 4, 7, 9. A third pass has no swaps, so it stops.

**Mistakes to avoid:** starting a search for the largest value with 0 when the data could be negative; writing test data with no expected result.

### 6 Programming

- Data types: INTEGER, REAL, CHAR, STRING, BOOLEAN.
- Use FOR when you know how many times to repeat. WHILE tests before the loop and REPEAT … UNTIL tests after it.
- DIV gives the whole part of a division and MOD gives the remainder.
- A function returns a value. A procedure does not.
- A local variable works only inside its own procedure or function. A global variable works everywhere.
- Good programs have meaningful names, comments and procedures.

**Worked example.** Ask until a mark is valid. REPEAT; OUTPUT "Enter a mark from 0 to 100"; INPUT Mark; UNTIL Mark >= 0 AND Mark <= 100. The loop runs at least once, and stops only for a mark in range.

**Mistakes to avoid:** using OR in place of AND in a range check; changing the loop counter inside a FOR loop.

### 7 Arrays, files and databases

- An array stores many items of one type under one name. An index picks out one item.
- Use one loop for a 1D array and a loop inside a loop for a 2D array.
- Files keep data after the program ends. Open, read or write, then close.
- A record is a row about one thing. A field is a column. A primary key is unique in every record.
- SQL order: SELECT, FROM, WHERE, ORDER BY.

**Worked example.** Table BOOKS has Title, Price and InStock. To list the titles under $10 in alphabetical order: SELECT Title FROM BOOKS WHERE Price < 10 ORDER BY Title ASCENDING;

**Mistakes to avoid:** leaving out quotation marks around text in SQL; choosing a surname as a primary key.

### 8 Boolean logic

- AND is 1 only if both inputs are 1. OR is 1 if at least one input is 1.
- NAND and NOR are the opposites of AND and OR. XOR is 1 if the inputs are different.
- Two inputs need 4 rows in a truth table. Three inputs need 8.
- Write rows in binary counting order: 000, 001, 010, and so on.
- Add a working column for the output of each gate.

**Worked example.** X = (A AND B) OR (NOT C). With A = 1, B = 0, C = 0: A AND B = 0, NOT C = 1, so X = 1.

**Mistakes to avoid:** mixing up OR with XOR when both inputs are 1; simplifying a circuit when asked to draw it as written.

## Topic tests

### Test 1: Data representation

| # | Question | Answer |
| --- | --- | --- |
| 1 | Convert 10110110 to denary. | 128 + 32 + 16 + 4 + 2 = 182 |
| 2 | Convert 93 to 8-bit binary and to hexadecimal. | 01011101 and 5D |
| 3 | Convert the hexadecimal number 3F to denary. | 3 × 16 + 15 = 63 |
| 4 | Add 01101011 and 01011010. Give the 8-bit answer, and say if there is overflow. | 11000101 (107 + 90 = 197). No overflow, as it is not more than 255 |
| 5 | Shift 00011100 two places to the left. What happens to its value? | 01110000. It is multiplied by 4, from 28 to 112 |
| 6 | Write −20 as an 8-bit two’s complement integer. | 11101100 |
| 7 | An image is 64 pixels by 128 pixels with a colour depth of 8 bits. Find its size in KiB. | 64 × 128 × 8 bits = 8192 bytes = 8 KiB |
| 8 | A sound is recorded for 10 seconds at 8000 samples a second with 16 bits a sample. Find its size in bytes. | 8000 × 16 × 10 ÷ 8 = 160 000 bytes |
| 9 | Why does Unicode need more storage than ASCII, and what is gained? | It uses more bits for each character, so it can represent many more characters, such as Urdu and emoji |
| 10 | Describe run-length encoding and name its type of compression. | Repeated data is stored as one value and the number of times it repeats. It is lossless |

### Test 2: Data transmission and the internet

| # | Question | Answer |
| --- | --- | --- |
| 1 | Name the three parts of a packet. | Header, payload and trailer |
| 2 | Give one advantage of serial over parallel transmission for a long cable. | Bits stay in order with no skew, or it needs fewer wires, so it is cheaper |
| 3 | What is half-duplex transmission? Give an example. | Data goes both ways but only one way at a time, such as a walkie-talkie |
| 4 | A system uses odd parity. Which byte has an error: 11010110 or 01110010? | 01110010. It has four 1s, which is even. The other has five, which is odd |
| 5 | How does a checksum find an error? | The sender calculates a value from the data and sends it. The receiver calculates it again, and if the two differ, it asks for the data again |
| 6 | Give two items that use a check digit. | Any two: barcodes, ISBNs, bank card numbers |
| 7 | Put in order what happens after you type a web address: page shown, DNS finds the IP address, browser asks DNS, browser requests the page from the web server. | Browser asks DNS, DNS finds the IP address, browser requests the page, page shown |
| 8 | What is the difference between session and persistent cookies? | Session cookies are deleted when the browser closes. Persistent ones stay until they expire or are deleted |
| 9 | What is a blockchain used for with digital currency? | It is a digital ledger with a time-stamped record of every transaction, which is very hard to change |
| 10 | Give two ways to protect an online account other than a strong password. | Any two: two-step verification, biometrics, privacy settings, checking links and spelling, keeping software updated |

### Test 3: Hardware

| # | Question | Answer |
| --- | --- | --- |
| 1 | What do the letters PC, MAR and ACC stand for? | Program counter, memory address register and accumulator |
| 2 | What happens in the decode stage? | The control unit works out what the instruction in the CIR means, using the instruction set |
| 3 | What is the job of the address bus? | It carries the address of the memory location to be read from or written to |
| 4 | Why might a dual-core processor not be twice as fast as a single-core one? | The cores must communicate, and some software cannot share its work between cores |
| 5 | Name a suitable sensor for (a) an automatic door (b) a street light (c) a washing machine filling with water. | (a) infrared, motion or pressure (b) light (c) level or pressure |
| 6 | Give one advantage of an OLED or LED screen for a phone compared with an older LCD backlit by a tube. | Uses less power, is thinner, or gives brighter colours |
| 7 | Why does a laptop usually have a solid-state drive? | It is fast, light, uses little power and has no moving parts to break when dropped |
| 8 | What is virtual memory and when is it used? | Part of secondary storage used as if it were RAM, when RAM is full |
| 9 | Give one benefit and one drawback of cloud storage. | Benefit: files can be reached from any device with the internet. Drawback: needs a connection, or less control over security |
| 10 | What is the function of a router? | It sends packets between networks to their correct destination, and can give devices IP addresses |

### Test 4: Software and emerging technologies

| # | Question | Answer |
| --- | --- | --- |
| 1 | Is each system or application software? (a) antivirus utility (b) spreadsheet | (a) system (b) application |
| 2 | State three functions of an operating system. | Any three: managing files, memory, peripherals and drivers, multitasking, user accounts, security, interrupts, providing an interface |
| 3 | What is an interrupt? | A signal sent to the processor to ask for its attention |
| 4 | Give one advantage of a high-level language and one of a low-level language. | High-level: easier to read and write, and works on different machines. Low-level: can control hardware directly and run fast |
| 5 | Why is an interpreter useful while a program is being developed? | It stops at the first error and shows where it is, so errors are easy to fix one by one |
| 6 | Why would a company sell the compiled version of its program? | It runs without a translator, and customers cannot see or copy the source code |
| 7 | What does an assembler do? | It translates assembly language into machine code |
| 8 | State three characteristics of a robot. | A mechanical structure, electrical parts such as sensors and motors, and it is programmable |
| 9 | Give one advantage and one disadvantage of using robots in a car factory. | Advantage: works all day with the same accuracy. Disadvantage: high set-up cost, or job losses |
| 10 | Which part of an expert system decides what conclusion to reach? | The inference engine |

### Test 5: Algorithm design

| # | Question | Answer |
| --- | --- | --- |
| 1 | Put the stages of the life cycle in order: testing, design, analysis, coding. | Analysis, design, coding, testing |
| 2 | What is meant by decomposition? | Breaking a problem into smaller parts that are easier to solve |
| 3 | Name the validation check: (a) a password has at least 8 characters (b) a form cannot be left empty (c) age must be from 11 to 18. | (a) length check (b) presence check (c) range check |
| 4 | A mark must be from 0 to 75. Give one normal, one abnormal and two extreme test values. | For example 40; 90; 0 and 75 |
| 5 | Describe double entry verification. | The data is typed twice, and the computer compares the two versions and reports any difference |
| 6 | Trace this: Total ← 0; FOR Count ← 1 TO 4; Total ← Total + Count; NEXT Count; OUTPUT Total. What is output? | 10 |
| 7 | Trace this: X ← 20; WHILE X > 5 DO; X ← X DIV 2; ENDWHILE; OUTPUT X. What is output? | 20, 10, 5, so the output is 5 |
| 8 | A list has 12 names. What is the largest number of comparisons a linear search can need? | 12 |
| 9 | Carry out one pass of a bubble sort on 8, 5, 6, 2 (ascending). | 5, 6, 2, 8 |
| 10 | Write pseudocode to input 30 marks and output how many are 50 or more. | Count ← 0; FOR Index ← 1 TO 30; INPUT Mark; IF Mark >= 50 THEN; Count ← Count + 1; ENDIF; NEXT Index; OUTPUT Count |

### Test 6: Programming

| # | Question | Answer |
| --- | --- | --- |
| 1 | Choose the best data type for (a) a phone number (b) the price of a book (c) whether a bill has been paid. | (a) STRING (b) REAL (c) BOOLEAN |
| 2 | What is the difference between a variable and a constant? | The value of a variable can change while the program runs. A constant stays the same |
| 3 | Find the value of 47 DIV 6 and 47 MOD 6. | 7 and 5 |
| 4 | What does IF Number MOD 2 = 0 test for? | Whether the number is even |
| 5 | Word ← "KARACHI". The first character is position 1. What is SUBSTRING(Word, 2, 3)? | "ARA" |
| 6 | How many times does this loop run: FOR I ← 3 TO 11 STEP 2? | 5 (I = 3, 5, 7, 9, 11) |
| 7 | A REPEAT loop always runs at least once. Why? | Its condition is tested at the end |
| 8 | Write a function in pseudocode that takes a length and a width and returns the area. | FUNCTION Area(Length : REAL, Width : REAL) RETURNS REAL; RETURN Length * Width; ENDFUNCTION |
| 9 | Give two benefits of using procedures. | Any two: code can be used again, easier to test, easier to read, several people can work on a program |
| 10 | Write one line that stores a random whole number from 1 to 6 in Dice. | Dice ← ROUND(RANDOM() * 5, 0) + 1 (or the equivalent in your language) |

### Test 7: Arrays, files and databases

| # | Question | Answer |
| --- | --- | --- |
| 1 | Declare in pseudocode an array called Scores for 20 whole numbers. | DECLARE Scores : ARRAY[1:20] OF INTEGER |
| 2 | Marks is a 2D array of 30 students and 5 tests. How many items does it hold? | 150 |
| 3 | Write pseudocode to add up all 20 values in Scores. | Total ← 0; FOR Index ← 1 TO 20; Total ← Total + Scores[Index]; NEXT Index |
| 4 | A[1]=4, A[2]=9, A[3]=6. What is output by: Max ← A[1]; FOR I ← 2 TO 3; IF A[I] > Max THEN; Max ← A[I]; ENDIF; NEXT I; OUTPUT Max? | 9 |
| 5 | Why should a program close a file after writing to it? | To make sure all the data is saved and the file can be used by other programs |
| 6 | Suggest a primary key for a table of school students, and explain. | Student ID, because each student has a different one |
| 7 | Choose the data type for each field: (a) DateOfBirth (b) HasLibraryCard (c) Postcode. | (a) date/time (b) Boolean (c) text/alphanumeric |
| 8 | Table CARS has Reg, Make, Year and Price. Write SQL to show the Reg and Price of every Toyota. | SELECT Reg, Price FROM CARS WHERE Make = "Toyota"; |
| 9 | Write SQL to count the cars made after 2020. | SELECT COUNT(Reg) FROM CARS WHERE Year > 2020; |
| 10 | What does this show? SELECT Make FROM CARS WHERE Price < 5000 OR Year < 2010 ORDER BY Price DESCENDING; | The make of each car that costs less than 5000 or was made before 2010, dearest first |

### Test 8: Boolean logic

| # | Question | Answer |
| --- | --- | --- |
| 1 | Give the output of each gate for inputs 1 and 1: AND, OR, NAND, NOR, XOR. | 1, 1, 0, 0, 0 |
| 2 | Which gate gives 1 only when both inputs are 0? | NOR |
| 3 | How many rows are in a truth table with three inputs? | 8 |
| 4 | Write the outputs of A XOR B for inputs 00, 01, 10, 11. | 0, 1, 1, 0 |
| 5 | X = (A OR B) AND (NOT A). Find X for A = 0, B = 1 and for A = 1, B = 1. | 1 and 0 |
| 6 | An alarm (X) sounds if the door is open (D = 1) and the system is on (S = 1), or if the panic button is pressed (P = 1). Write the logic expression. | X = (D AND S) OR P |
| 7 | For that alarm, how many of the 8 rows give X = 1? | 5 |
| 8 | Write a logic expression that gives the same output as A NAND B using only NOT and AND. | NOT (A AND B) |
| 9 | X = (A NAND B) AND (B OR C). Find X when A = 1, B = 1, C = 0. | A NAND B = 0, so X = 0 |
| 10 | A fan (F) runs when it is hot (H = 1) and the window is not open (W = 0). Write the expression and name the two gates. | F = H AND (NOT W). One NOT gate and one AND gate |

## Formula sheet

### Number systems and sizes

| Formula | What it finds |
| --- | --- |
| 128 64 32 16 8 4 2 1 | Place values in 8-bit binary |
| −128 64 32 16 8 4 2 1 | Place values in 8-bit two’s complement |
| image size = width × height × colour depth | Bits |
| sound size = sample rate × sample resolution × length | Bits |
| bits / 8 | Bytes |
| bytes / 1024 | KiB |

### Pseudocode to know

| Pseudocode | What it does |
| --- | --- |
| INPUT Name / OUTPUT Name | Get and show data |
| IF … THEN … ELSE … ENDIF | Selection |
| CASE OF … OTHERWISE … ENDCASE | Selection with many options |
| FOR … TO … NEXT | Count-controlled loop |
| WHILE … DO … ENDWHILE | Pre-condition loop |
| REPEAT … UNTIL | Post-condition loop |

### SQL to know

| SQL | What it does |
| --- | --- |
| SELECT … FROM … WHERE … ORDER BY … | Choose fields, table, condition and order |
| SUM(field) | Adds the values in a number field |
| COUNT(field) | Counts the records |
