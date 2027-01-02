## Exam guide

| Paper | Time | Marks |
| --- | --- | --- |
| Paper 1: Theory Fundamentals | 1 hour 30 minutes | 75 marks, 25% of A Level |
| Paper 2: Problem-solving and Programming Skills | 2 hours | 75 marks, 25% of A Level |
| Paper 3: Advanced Theory | 1 hour 30 minutes | 75 marks, 25% of A Level |
| Paper 4: Practical | 2 hours 30 minutes | 75 marks, 25% of A Level |

- **AS Level:** Papers 1 and 2. **A Level:** Papers 3 and 4. Calculators are not allowed in any paper.
- **Pace:** about 1 minute 12 seconds a mark in Papers 1 and 3, and over a minute and a half in Paper 2.
- **Paper 2:** write in pseudocode. Use the style of Cambridge’s pseudocode guide and indent your code.
- **Paper 4:** you program on a computer in Java, Visual Basic or Python. Save your evidence after each part.
- **“Describe” and “explain”:** give the point, then how or why. One word rarely earns two marks.
- **Context:** if the question is about a hospital or a shop, your answer must mention it.

AS Level is Papers 1 and 2, worth 50% each. The full A Level is all four papers. Calculators are not allowed. This applies to exams in 2027, 2028 and 2029. Source: [Cambridge 9618 syllabus, 2027 to 2029](https://www.cambridgeinternational.org/Images/721397-2027-2029-syllabus.pdf), checked 2 January 2027.

## Syllabus checklist

### 1 Information representation and communication

- [ ] Number systems, binary and characters (1.1)
- [ ] Images, sound and compression (1.2 and 1.3)
- [ ] Networks, IP addresses and the internet (2.1)

### 2 Hardware and processor fundamentals

- [ ] Storage, memory, devices and control systems (3.1)
- [ ] Logic gates and circuits (3.2)
- [ ] CPU, registers and the fetch-execute cycle (4.1)
- [ ] Assembly language and bit manipulation (4.2 and 4.3)

### 3 System software, security and ethics

- [ ] Operating systems, utilities and libraries (5.1)
- [ ] Language translators and IDEs (5.2)
- [ ] Security and data integrity (6.1 and 6.2)
- [ ] Ethics, licences and AI (7.1)

### 4 Databases

- [ ] Relational databases and keys (8.1)
- [ ] Normalisation (8.1)
- [ ] DBMS and SQL (8.2 and 8.3)

### 5 Algorithms, data types and structures

- [ ] Abstraction, decomposition and algorithms (9.1 and 9.2)
- [ ] Data types, records and arrays (10.1 and 10.2)
- [ ] Text files and abstract data types (10.3 and 10.4)

### 6 Programming and software development

- [ ] Constructs, procedures and functions (11.1 to 11.3)
- [ ] Life cycles and program design (12.1 and 12.2)
- [ ] Testing and maintenance (12.3)

### 7 Advanced data and communication

- [ ] User-defined types and file organisation (13.1 and 13.2)
- [ ] Floating-point numbers (13.3)
- [ ] Protocols and switching (14.1 and 14.2)

### 8 Processors, virtual machines and Boolean algebra

- [ ] RISC, CISC and parallel processing (15.1)
- [ ] Virtual machines (15.1)
- [ ] Flip-flops, adders, Boolean algebra and K-maps (15.2)

### 9 Operating systems, security and AI

- [ ] Scheduling, memory management and translation (16)
- [ ] Encryption and digital certificates (17)
- [ ] Graphs, neural networks and machine learning (18)

### 10 Further algorithms and programming

- [ ] Searching, sorting and Big O (19.1)
- [ ] Abstract data types and recursion (19.1 and 19.2)
- [ ] Paradigms, objects, files and exceptions (20)

## Smart notes

### 1 Information representation and communication

- 1 kibibyte = 1024 bytes and 1 kilobyte = 1000 bytes.
- Two’s complement: the leftmost bit is negative. To change sign, invert all bits and add 1.
- Overflow: the result needs more bits than there are, such as two positives that give a negative.
- Bitmap size in bits = width × height × colour depth. A vector graphic stores drawing objects with properties.
- Lossless compression gets all the data back (such as RLE). Lossy removes some for good.
- IPv4 has 32 bits. IPv6 has 128 bits. A private address is seen only inside a network. DNS changes a domain name to an IP address.

**Worked example.** −37 in 8-bit two’s complement. 37 = 00100101. Invert: 11011010. Add 1: 11011011. Check: −128 + 64 + 16 + 8 + 2 + 1 = −37.

**Mistakes to avoid:** mixing up bits and bytes; saying that RLE makes every file smaller.

### 2 Hardware and processor fundamentals

- SRAM uses flip-flops, is fast and costs more (cache). DRAM uses capacitors, needs refreshing and is cheaper (main memory).
- Monitoring only records or warns. Control also changes something through an actuator, with feedback.
- Fetch: MAR ← [PC]. PC ← [PC] + 1. MDR ← [[MAR]]. CIR ← [MDR].
- Interrupts are checked at the end of each fetch-execute cycle. Registers are saved, the ISR runs, and they are restored.
- Addressing: immediate (the value), direct (at the address), indirect (address at the address), indexed (address + IX), relative.
- Mask bits: AND with 0 clears, OR with 1 sets, XOR with 1 toggles.

**Worked example.** Location 50 holds 60, and location 60 holds 7. LDM #50 puts 50 in ACC. LDD 50 puts 60. LDI 50 goes to 60, so ACC is 7. With IX = 10, LDX 50 reads 50 + 10 = 60, so ACC is 7.

**Mistakes to avoid:** writing that the PC holds the instruction, when it holds the address of the next one; using an arithmetic shift for a logical one.

### 3 System software, security and ethics

- An OS manages memory, files, security, hardware and processes, and gives a user interface.
- A DLL is loaded only when needed and can be shared by programs, so files are smaller.
- A compiler translates the whole program and makes an executable file. An interpreter translates and runs one line at a time.
- Security keeps data safe from loss or access. Privacy controls who may see it. Integrity means it is correct.
- Validation checks that data is reasonable. Verification checks that it was copied or entered correctly.
- Licences: free software and open source give the code. Shareware is a trial. Commercial software is paid for.

**Worked example.** Even parity, seven bits 1011001 have four 1s, so the parity bit is 0. If two bits change on the way, parity is still even, and the error is not found. A parity block or checksum can help.

**Mistakes to avoid:** saying that validation makes data correct; mixing up phishing (email) and pharming (code that redirects).

### 4 Databases

- A file-based approach repeats data, which wastes space and lets copies disagree.
- Primary key: identifies each record. Foreign key: a primary key from another table. Candidate key: could have been the primary key.
- Referential integrity: each foreign key value must exist in the linked table.
- 1NF: no repeating groups. 2NF: also no partial dependency on part of the key. 3NF: also no non-key dependency.
- Many-to-many needs a link table with two foreign keys.
- DDL makes or changes the structure. DML queries or changes the data.

**Worked example.** LOAN(StudentID, BookID, Date, StudentName). The key is StudentID with BookID and Date. StudentName depends only on StudentID, so the table is not in 2NF. Move it to STUDENT(StudentID, StudentName).

**Mistakes to avoid:** forgetting quotation marks round text in SQL; writing SUM when COUNT is needed.

### 5 Algorithms, data types and structures

- Abstraction keeps only the details that matter. Decomposition breaks a problem into smaller ones.
- Stepwise refinement adds detail until each step can be programmed.
- A record holds fields of different types. An array holds items of one type with an index.
- Files keep data after a program ends. Open FOR READ, WRITE or APPEND, and close them.
- Stack: last in, first out. Queue: first in, first out. Linked list: nodes with pointers.
- A circular queue uses the array again when its pointers reach the end.

**Worked example.** Bubble sort on 7, 3, 9, 4. First pass: 3, 7, 9, 4 → 3, 7, 4, 9. Second pass: 3, 4, 7, 9. The largest item is in place after each pass, and a pass with no swaps means that the list is sorted.

**Mistakes to avoid:** opening a file FOR WRITE to add a line, which deletes the old data; popping from an empty stack with no check.

### 6 Programming and software development

- Use FOR for a known number of repeats, WHILE when it may not run at all, and REPEAT when it must run once or more.
- A function returns a value and is used in an expression. A procedure is run with CALL.
- By value passes a copy. By reference passes the address, so the original can change.
- Waterfall: fixed stages in order. Iterative: repeated versions. RAD: fast prototypes with users.
- Errors: syntax (breaks the rules), logic (wrong result) and run-time (stops while running).
- Maintenance: corrective fixes faults, adaptive meets changes, and perfective improves.

**Worked example.** FUNCTION IsEven(N : INTEGER) RETURNS BOOLEAN; IF N MOD 2 = 0 THEN RETURN TRUE ELSE RETURN FALSE ENDIF; ENDFUNCTION. Use it in a line such as IF IsEven(Total) THEN …

**Mistakes to avoid:** using a function’s name as a statement on its own; forgetting to change the condition inside a WHILE loop.

### 7 Advanced data and communication

- Non-composite types: enumerated and pointer. Composite types: record, set and class.
- Serial files are in order of arrival. Sequential files are ordered by key. Random files use a hash of the key.
- More mantissa bits give more precision. More exponent bits give more range.
- Normalised: a positive mantissa starts 0.1 and a negative one 1.0.
- TCP/IP layers: Application, Transport, Internet, Link.
- Packet switching: packets may take different routes and are put in order at the end. Circuit switching keeps one path for the whole call.

**Worked example.** Mantissa 0.1011000, exponent 0011. Mantissa = 1/2 + 1/8 + 1/16 = 0.6875. Exponent = 3. Value = 0.6875 × 8 = 5.5.

**Mistakes to avoid:** reading a two’s complement exponent as positive; saying that packets always arrive in order.

### 8 Processors, virtual machines and Boolean algebra

- RISC: few simple, fixed-length instructions, many registers, good pipelining. CISC: many complex ones of different lengths.
- Pipelining overlaps the stages of several instructions, so more finish in a given time.
- SISD, SIMD, MISD, MIMD: single or multiple instruction streams with single or multiple data streams.
- A virtual machine is software that acts as a whole computer. It is useful for testing, but slower.
- De Morgan: NOT (A AND B) = NOT A OR NOT B, and NOT (A OR B) = NOT A AND NOT B.
- Half adder: Sum = A XOR B, Carry = A AND B. An SR flip-flop stores one bit. A JK has no invalid state.

**Worked example.** Simplify A.B + A.B̅ + A̅.B. First two terms: A.(B + B̅) = A. Then A + A̅.B = A + B.

**Mistakes to avoid:** grouping 3 or 6 cells in a K-map, when groups must be 1, 2, 4 or 8; forgetting that a K-map wraps round its edges.

### 9 Operating systems, security and AI

- Process states: ready, running and blocked. Scheduling: round robin, shortest job first, first come first served, shortest remaining time.
- Paging uses fixed-size blocks. Segmentation uses logical parts of different sizes. Too many page swaps is disk thrashing.
- Compilation: lexical analysis, syntax analysis, code generation, optimisation.
- Symmetric: one shared key. Asymmetric: encrypt with the public key, and only the private key decrypts.
- Digital signature: a hash of the message, encrypted with the sender’s private key.
- Supervised learning uses labelled data. Unsupervised finds patterns. Reinforcement learning uses rewards.

**Worked example.** (3 + 4) * 5 in Reverse Polish is 3 4 + 5 *. Stack: push 3, push 4, + gives 7, push 5, * gives 35.

**Mistakes to avoid:** saying that a digital signature hides the message; mixing up Dijkstra, which has no estimate, with A*, which adds a heuristic.

### 10 Further algorithms and programming

- Binary search needs sorted data. It halves the list each time: O(log n). Linear search is O(n).
- Bubble and insertion sort are O(n²) at worst. Insertion sort is close to O(n) on nearly sorted data.
- Binary tree: smaller items go left, larger go right.
- Recursion needs a base case, a general case that calls itself, and steps that reach the base case. Each call uses the stack.
- Encapsulation keeps attributes private, with getters and setters. Inheritance lets a child class use a parent’s. Polymorphism gives a method a different form in a child class.
- Exception handling deals with run-time errors, such as a missing file, so the program does not crash.

**Worked example.** Python: def fact(n): return 1 if n == 0 else n * fact(n − 1). fact(3) = 3 × fact(2) = 3 × 2 × fact(1) = 3 × 2 × 1 × fact(0) = 6. The calls unwind from fact(0).

**Mistakes to avoid:** using binary search on unsorted data; recursion with no base case, which causes stack overflow.

## Topic tests

### Test 1: Information representation and communication

| # | Question | Answer |
| --- | --- | --- |
| 1 | Convert 1011 0110 (unsigned) to denary and hexadecimal. | 182 and B6 |
| 2 | Write 95 in Binary Coded Decimal. | 1001 0101 |
| 3 | Which denary number is the 8-bit two’s complement integer 11100100? | −28 |
| 4 | Add 01100100 and 00111001 as 8-bit two’s complement integers, and comment. | 10011101. Overflow: two positives have given a negative (100 + 57 = 157 is above 127) |
| 5 | A bitmap is 2000 by 1500 pixels with 16-bit colour. Find the size in megabytes, without the header. | 6 MB |
| 6 | What happens to sound quality and file size when the sampling resolution rises? | Each sample is closer to the real amplitude, so quality improves. The file gets larger |
| 7 | Show WWWWWBBBW with run-length encoding, and say when RLE works badly. | W5B3W1. It works badly when there are few repeated values |
| 8 | Give two differences between client-server and peer-to-peer networks. | Client-server has a central server with central security and back-up. Peer-to-peer shares files between equal computers, with no central control |
| 9 | How does CSMA/CD deal with collisions on Ethernet? | A device checks that the line is free, sends, and listens. After a collision it stops, waits a random time and sends again |
| 10 | What is the difference between on-demand and real-time bit streaming? | On-demand: stored files that can be paused and replayed. Real-time: live events that are sent as they happen |

### Test 2: Hardware and processor fundamentals

| # | Question | Answer |
| --- | --- | --- |
| 1 | Give two differences between RAM and ROM. | RAM is volatile and can be changed. ROM keeps its data with no power and is usually only read |
| 2 | Why does an oven thermostat count as a control system? | It uses the temperature reading to switch the heater on or off, and the new temperature is fed back |
| 3 | Which register holds the address of the memory location to be read? | The memory address register (MAR) |
| 4 | Explain how a wider address bus helps. | More memory locations can be addressed directly, 2ⁿ for n lines |
| 5 | Give three events that cause an interrupt. | Any three: key press, printer out of paper, division by zero, timer, hardware fault |
| 6 | Which logic gate gives 1 only when its inputs differ? | XOR |
| 7 | Write the logic expression for: alarm X sounds if door D is open (1) and system S is on (1), or if button B is pressed. | X = (D AND S) OR B |
| 8 | ACC holds 01101011. Give ACC after LSL #2. | 10101100 |
| 9 | ACC holds 10110101. Write one instruction that sets bit 3 to 1 and leaves the others. (Bit 0 is on the right.) | OR #8 (or OR B00001000), which gives 10111101 |
| 10 | What happens in the first pass of a two-pass assembler? | Labels are put in a symbol table with their addresses, comments are removed, and instructions are checked |

### Test 3: System software, security and ethics

| # | Question | Answer |
| --- | --- | --- |
| 1 | Name two utility programs and what each does. | For example defragmentation puts the parts of files together, and back-up makes copies of data |
| 2 | Why might a programmer use an interpreter while writing and a compiler at the end? | The interpreter stops at each error, which helps debugging. The compiled program runs faster and hides the source code |
| 3 | Give two features of an IDE that help to find errors. | Breakpoints and single stepping (also a report window or dynamic syntax checks) |
| 4 | State the difference between data security and data privacy. | Security protects data against loss and unauthorised access. Privacy is about who is allowed to see or share it |
| 5 | How does a firewall protect a network? | It examines incoming and outgoing traffic against set rules, and blocks what does not meet them |
| 6 | Choose a validation check for (a) a mark from 0 to 75 (b) a code such as AB123 (c) a compulsory field. | (a) range check (b) format check (c) presence check |
| 7 | What is a check digit, and name one error that it finds. | An extra digit calculated from the others. It finds a wrong or swapped digit |
| 8 | What is the difference between double entry and a visual check? | Double entry: data is typed twice and the computer compares. Visual: the user compares the screen with the source |
| 9 | Which licence lets users see, change and share the source code: shareware, commercial or open source? | Open source |
| 10 | Give one benefit and one concern of AI in hospitals. | Benefit: fast, accurate reading of scans. Concern: who is responsible for a mistake, privacy of data, or loss of jobs |

### Test 4: Databases

| # | Question | Answer |
| --- | --- | --- |
| 1 | Define tuple and attribute. | A tuple is a row (record). An attribute is a column (field) |
| 2 | Name the relationship between (a) a teacher and a form group with one teacher each (b) students and subjects. | (a) one-to-one (b) many-to-many |
| 3 | Why is a table in 1NF with a single-field primary key already in 2NF? | There can be no dependency on only part of the key |
| 4 | EMPLOYEE(EmpID, Name, DeptID, DeptName). Is it in 3NF? Explain. | No. DeptName depends on DeptID, which is not the key |
| 5 | Put that table into 3NF. | EMPLOYEE(EmpID, Name, DeptID) and DEPARTMENT(DeptID, DeptName) |
| 6 | What is a data dictionary? | Data about the database: table and field names, types, keys, relationships and validation rules |
| 7 | Write SQL to show Name from STUDENT for Year 12, in alphabetical order. | SELECT Name FROM STUDENT WHERE Year = 12 ORDER BY Name; |
| 8 | Write SQL to count the students in each Year of STUDENT. | SELECT Year, COUNT(StudentID) FROM STUDENT GROUP BY Year; |
| 9 | Write SQL to change the Price of product P7 in PRODUCT to 4.50. | UPDATE PRODUCT SET Price = 4.50 WHERE ProductID = 'P7'; |
| 10 | Write SQL to show each student’s Name and the Date of their loans, from STUDENT and LOAN. | SELECT STUDENT.Name, LOAN.Date FROM STUDENT INNER JOIN LOAN ON STUDENT.StudentID = LOAN.StudentID; |

### Test 5: Algorithms, data types and structures

| # | Question | Answer |
| --- | --- | --- |
| 1 | Choose a data type for (a) a phone number (b) a price (c) whether a fee is paid. | (a) STRING (b) REAL (c) BOOLEAN |
| 2 | Write pseudocode for a record type Book with Title, Pages and OnLoan. | TYPE Book; DECLARE Title : STRING; DECLARE Pages : INTEGER; DECLARE OnLoan : BOOLEAN; ENDTYPE |
| 3 | Declare an array for the marks of 30 students in 5 tests. | DECLARE Mark : ARRAY[1:30, 1:5] OF INTEGER |
| 4 | How many comparisons does a linear search need, at most, for 400 items? | 400 |
| 5 | Push A, B, C on a stack, pop twice, push D, pop once. What is left? | A |
| 6 | Add 5, 8, 2 to a queue, remove one, add 6. Give the queue from the front. | 8, 2, 6 |
| 7 | Write pseudocode to count the lines in Names.txt. | OPENFILE "Names.txt" FOR READ; Count ← 0; WHILE NOT EOF("Names.txt"); READFILE "Names.txt", Line; Count ← Count + 1; ENDWHILE; CLOSEFILE "Names.txt" |
| 8 | In a linked list, what must change to delete a node in the middle? | The pointer of the node before it is set to the node after it. The deleted node joins the free list |
| 9 | Give a real use of a stack and one of a queue. | Stack: undo, or return addresses for calls. Queue: print jobs, or a keyboard buffer |
| 10 | What is an identifier table? | A list of the variables and constants in an algorithm with data types and descriptions |

### Test 6: Programming and software development

| # | Question | Answer |
| --- | --- | --- |
| 1 | Give the values: 17 DIV 5, 17 MOD 5. | 3 and 2 |
| 2 | Total ← 0; FOR I ← 1 TO 4; Total ← Total + I * I; NEXT I. Give the final Total. | 30 |
| 3 | X ← 3; REPEAT; X ← X * 2; UNTIL X > 20. Give the final X. | 24 |
| 4 | Write pseudocode that asks for a mark until it is from 0 to 100. | REPEAT; OUTPUT "Mark?"; INPUT Mark; UNTIL Mark >= 0 AND Mark <= 100 |
| 5 | PROCEDURE Swap needs two parameters. How should they be passed, and why? | BYREF, so that the changes are seen in the calling program |
| 6 | Which life cycle suits a project with fixed, clear requirements? Give one drawback. | Waterfall. It is hard to go back, and the user sees nothing until late |
| 7 | What does a structure chart show? | Modules, how they are linked in a hierarchy, and the parameters passed between them |
| 8 | Give normal, boundary and abnormal test data for an age from 11 to 18. | Normal 14, boundary 11 or 18, abnormal “ten” or −3 |
| 9 | What is the difference between white-box and black-box testing? | White-box tests every path through the code. Black-box compares inputs and outputs with no view of the code |
| 10 | Who does alpha testing and who does beta testing? | Alpha: people inside the software company. Beta: chosen users outside it |

### Test 7: Advanced data and communication

Everything in this topic is A Level work (Paper 3). In the answers below, the mantissa has 8 bits and the exponent 4 bits, both in two’s complement.

| # | Question | Answer |
| --- | --- | --- |
| 1 | Define an enumerated type for the four seasons in pseudocode. | TYPE Season = (Spring, Summer, Autumn, Winter) |
| 2 | Mantissa 0.1100000, exponent 1110. Find the denary value. | 0.75 × 2⁻² = 0.1875 |
| 3 | Mantissa 1.0100000, exponent 0010. Find the denary value. | −0.75 × 4 = −3 |
| 4 | Write 6.5 in normalised form. | 0.1101000, exponent 0011 |
| 5 | Why can 0.1 not be stored exactly in binary floating point? | Its binary fraction repeats for ever, so it is cut short or rounded |
| 6 | A random file uses the hash Key MOD 1000. Where is key 45 327 stored, and what happens if the place is full? | Address 327. Use the next free place, or an overflow area |
| 7 | Which access suits a payroll that processes every employee, and which suits a seat booking? | Sequential access. Direct access |
| 8 | Match: SMTP, IMAP, FTP, BitTorrent with sending email, peer-to-peer sharing, file transfer, reading email. | SMTP sending email, IMAP reading email, FTP file transfer, BitTorrent peer-to-peer sharing |
| 9 | What does the Transport layer do when a message is sent? | It splits the data into packets, adds port and sequence numbers, and (with TCP) checks that they arrive |
| 10 | Give one advantage of packet switching and one of circuit switching. | Packet: uses the network efficiently and finds another route after a fault. Circuit: a steady path with data in order |

### Test 8: Processors, virtual machines and Boolean algebra

Everything in this topic is A Level work (Paper 3).

| # | Question | Answer |
| --- | --- | --- |
| 1 | Give two reasons why pipelining works well on RISC processors. | Instructions have a fixed length, and most take one clock cycle |
| 2 | A pipeline has 5 stages. How many cycles do 10 instructions take with no stalls, and without pipelining? | 14, against 50 |
| 3 | Which architecture applies one instruction to many data items at once? Give a use. | SIMD. Graphics or image processing |
| 4 | Describe a massively parallel computer. | Many processors linked by a network, working together on one task and passing messages |
| 5 | Give one use and one limit of a virtual machine. | Use: run old software or test on another operating system. Limit: slower than the real machine, as it shares hardware |
| 6 | Simplify A + A.B. | A |
| 7 | Use De Morgan to rewrite NOT (A̅ . B). | A + B̅ |
| 8 | Simplify (A + B).(A + B̅). | A |
| 9 | Give Sum and Carry-out of a full adder for A = 1, B = 1 and Carry-in = 1. | Sum 1 and Carry-out 1 |
| 10 | Why is the input S = 1, R = 1 a problem for an SR flip-flop made from NOR gates? | Both outputs become 0, so Q and its opposite are equal, which is not allowed. The next state is uncertain |

### Test 9: Operating systems, security and AI

Everything in this topic is A Level work (Paper 3).

| # | Question | Answer |
| --- | --- | --- |
| 1 | A running process asks for data from disk. Which state does it enter, and where does it go next? | Blocked, and then ready when the data arrives |
| 2 | Jobs take 8, 3 and 5 ms and arrive together. Find the mean waiting time with shortest job first. | (0 + 3 + 8) ÷ 3 = 3.67 ms |
| 3 | Why does round robin suit a computer with many users? | Each process gets a short time slice in turn, so no user waits for long |
| 4 | What does lexical analysis do? | Removes spaces and comments, changes keywords and names into tokens, and builds the symbol table |
| 5 | Evaluate the Reverse Polish expression 8 2 3 * − 4 +. | 8 − 6 + 4 = 6 |
| 6 | In BNF, <digit> ::= 0|1|2 and <code> ::= <digit>|<digit><code>. Is 2101 a valid code? Is 23? | 2101 is valid. 23 is not, as 3 is not a digit in this grammar |
| 7 | Amna sends Bilal a secret message with asymmetric encryption. Which key does she use, and which does he use? | She uses Bilal’s public key. He uses his private key |
| 8 | Name two items in a digital certificate. | Any two: owner’s name, owner’s public key, issuer (certificate authority), its signature, serial number, dates |
| 9 | Paths from S to G: S–A 4, S–B 2, B–A 1, A–G 5, B–G 8. Find the shortest path with Dijkstra. | S, B, A, G with cost 8 |
| 10 | What is back propagation? | The error at the output of a neural network is passed back through the layers, and weights are changed to make it smaller |

### Test 10: Further algorithms and programming

Everything in this topic is A Level work (Papers 3 and 4).

| # | Question | Answer |
| --- | --- | --- |
| 1 | What is the greatest number of comparisons for a binary search of 1000 items? | 10 |
| 2 | Insertion sort on 6, 2, 8, 5: give the list after each item is placed. | 2, 6, 8, 5, then 2, 6, 8, 5, then 2, 5, 6, 8 |
| 3 | Insert 50, 30, 70, 40, 60 into an empty binary tree. Name the children of 50 and of 70. | 50: 30 and 70. 70: 60 on the left. (40 is right of 30) |
| 4 | F(1) = 1 and F(n) = F(n − 1) + n. Find F(5). | 15 |
| 5 | Give one advantage and one drawback of recursion compared with a loop. | Advantage: shorter code for problems such as trees. Drawback: uses more memory on the stack |
| 6 | Class Account has Balance as private. How does other code read and change it? | With public methods: a getter such as GetBalance and a method such as Deposit |
| 7 | SavingsAccount is a kind of Account with an interest rate. Name the OOP feature, and give one benefit. | Inheritance. Code in Account is used again and not written twice |
| 8 | What is containment (aggregation)? Give an example. | An object is made with other objects inside it, such as a Team that holds Player objects |
| 9 | Facts: parent(ali, sara). parent(sara, omar). Write a rule for grandparent(X, Z). | grandparent(X, Z) IF parent(X, Y) AND parent(Y, Z) |
| 10 | When should a program use exception handling? Give two cases. | Any two: opening a file that may be missing, turning text into a number, division by zero, a lost connection |

## Formula sheet

### Conversions and sizes

| Formula | What it finds |
| --- | --- |
| bits = width × height × colour depth | Bitmap image |
| bits = sampling rate × resolution × seconds | Sound (× 2 for stereo) |
| value = mantissa × 2^(exponent) | Floating-point number |
| 2ⁿ | Different values with n bits |

### Boolean algebra

| Rule | Name or use |
| --- | --- |
| NOT (A AND B) = NOT A OR NOT B | De Morgan |
| NOT (A OR B) = NOT A AND NOT B | De Morgan |
| A + A.B = A | Absorption |
| A.(B + C) = A.B + A.C | Distribution |

### Big O

| Order | Example |
| --- | --- |
| O(1) | Push or pop on a stack |
| O(log n) | Binary search |
| O(n) | Linear search |
| O(n²) | Bubble and insertion sort at worst |
