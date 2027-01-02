## Exam guide

| Paper | Time | Marks |
| --- | --- | --- |
| Paper 1: Computer Systems | 1 hour 45 minutes | 75 marks, 50% |
| Paper 2: Algorithms, Programming and Logic | 1 hour 45 minutes | 75 marks, 50% |

- **Pseudocode only:** in Paper 2, answers in programming code get no marks, except in the last, 15-mark scenario question.
- **Scenario question:** you may use pseudocode, Python, Visual Basic or Java. Plan inputs, processes and outputs first.
- **No calculators:** learn the powers of 2 up to 1024, and practise hexadecimal.
- **Pace:** 75 marks in 105 minutes on each paper.
- **Describe questions:** use technical words, and link each step to the next.
- **In this kit:** semicolons separate lines of pseudocode.

Everyone takes both papers, and calculators are not allowed. Grades run from A* to E. This applies to exams in 2026, 2027 and 2028. Cambridge has a revised syllabus coming for 2029. Source: [Cambridge 2210 syllabus, 2026 to 2028](https://www.cambridgeinternational.org/Images/697287-2026-2028-syllabus.pdf), checked 2 January 2027.

## Syllabus checklist

### 1 Data representation

- [ ] Binary, denary, hexadecimal and their uses (1.1)
- [ ] Addition, overflow, logical shifts and two’s complement (1.1)
- [ ] Character sets, sound and images (1.2)
- [ ] File sizes and compression (1.3)

### 2 Data transmission and the internet

- [ ] Packets and types of transmission (2.1)
- [ ] Error detection (2.2)
- [ ] Encryption (2.3)
- [ ] Web browsers, URLs, HTTP and DNS (5.1)
- [ ] Digital currency and security threats (5.2 and 5.3)

### 3 Hardware

- [ ] Von Neumann architecture and the CPU (3.1)
- [ ] Embedded systems (3.1)
- [ ] Input, output and sensors (3.2)
- [ ] Storage (3.3)
- [ ] NICs, MAC and IP addresses, and routers (3.4)

### 4 Software and emerging technologies

- [ ] Types of software and the operating system (4.1)
- [ ] Languages, translators and IDEs (4.2)
- [ ] Automated systems (6.1)
- [ ] Robotics (6.2)
- [ ] Artificial intelligence (6.3)

### 5 Algorithm design

- [ ] Life cycle and ways to show a design (7)
- [ ] Explaining the purpose of an algorithm (7)
- [ ] Standard methods: search, sort, total, count, maximum, minimum and average (7)
- [ ] Validation, verification and test data (7)
- [ ] Trace tables, and correcting errors (7)

### 6 Programming

- [ ] Variables, constants and data types (8.1)
- [ ] IF, CASE and nested statements (8.1)
- [ ] FOR, WHILE and REPEAT loops (8.1)
- [ ] Strings, operators and library routines (8.1)
- [ ] Procedures, functions, parameters and scope (8.1)

### 7 Arrays, files and databases

- [ ] 1D and 2D arrays, and using loops with them (8.2)
- [ ] Reading and writing files (8.3)
- [ ] Table design, data types and primary keys (9)
- [ ] Writing and reading SQL (9)

### 8 Boolean logic

- [ ] The six logic gates (10)
- [ ] Circuits from expressions, and expressions from circuits (10)
- [ ] Truth tables with up to three inputs (10)
- [ ] Logic from a problem statement (10)

## Smart notes

### 1 Data representation

- Computers use binary because their circuits have two states, on and off.
- Hexadecimal is shorter to read than binary. It is used for colour codes, MAC addresses, IPv6 and error codes.
- A logical shift right by 1 divides by 2, and bits that fall off the end are lost.
- A higher sample rate or resolution gives better sound but a bigger file.
- Lossy compression, such as MP3 and JPEG, removes data for good. Lossless keeps everything.

**Worked example.** Hex to binary: 2C. 2 is 0010 and C (12) is 1100, so 2C = 00101100 = 32 + 8 + 4 = 44.

**Mistakes to avoid:** writing 10 in place of A in hexadecimal; using 1000 where the question wants 1024.

### 2 Data transmission and the internet

- Parallel transmission sends several bits at once on separate wires. It is fast over short distances, but bits can arrive skewed.
- USB is a serial connection. It is universal, and the plug fits only one way or detects the device by itself.
- Automatic repeat query (ARQ) uses acknowledgements and timeouts to resend lost data.
- A URL has a protocol, a domain name and a file name.
- SSL and HTTPS encrypt data between a browser and a web server. A padlock shows it is on.
- DDoS floods a server with requests from many computers. Brute force tries every password.

**Worked example.** Three bytes are sent with even parity and a parity byte. Row 2 and column 5 both have an odd count. The wrong bit is where they cross, so the receiver can correct it.

**Mistakes to avoid:** confusing a firewall with antivirus software; saying that encryption stops data from being intercepted, when it only makes it meaningless.

### 3 Hardware

- In the von Neumann model, data and instructions are held in the same memory.
- Buses: address bus, data bus and control bus.
- An embedded system does one dedicated job, as in a washing machine or a car.
- A capacitive touch screen senses the charge on a finger. A resistive screen senses pressure. An infrared one senses a broken beam.
- IPv4 uses 32 bits in four denary numbers. IPv6 uses 128 bits in hexadecimal.
- An IP address can be static (it stays the same) or dynamic (it changes).

**Worked example.** Clock speed 3.0 GHz means 3 thousand million cycles a second. A quad-core chip can run four instructions at the same time, but only if the work can be divided.

**Mistakes to avoid:** writing that RAM stores files when the power is off; mixing up MAC (fixed) with IP (can change).

### 4 Software and emerging technologies

- Firmware is stored in ROM and lets the hardware start and the operating system load.
- Software interrupts include division by zero. Hardware interrupts include pressing a key or moving the mouse.
- A compiler reports all errors in one list at the end. An interpreter stops at each error.
- Automated systems combine sensors, a microprocessor and actuators.
- AI systems collect data, follow rules, and can reason, learn and adapt.

**Worked example.** A hospital expert system asks a patient questions through its interface. The inference engine uses the rule base on the facts in the knowledge base and suggests a diagnosis, with reasons.

**Mistakes to avoid:** saying that AI always learns, when an expert system may only follow rules; forgetting the actuator in an automated system.

### 5 Algorithm design

- Abstraction keeps the key details and leaves out the rest.
- To find a minimum, start with the first value, then compare each of the others.
- Average = total ÷ count. Work out the total in the loop and the average after it.
- A flag, such as Found, stops a search when the item is there.
- In a trace table, make one column for each variable and one for output. Start a new row when a value changes.

**Worked example.** Trace: A ← 2; B ← 1; REPEAT; B ← B * A; A ← A + 1; UNTIL A > 4; OUTPUT B. (A, B) goes (2, 1), (3, 2), (4, 6), (5, 24). Output is 24.

**Mistakes to avoid:** putting the average calculation inside the loop; filling a trace table with what you expect, not what the code does.

### 6 Programming

- Use ← to give a value and = to compare.
- CASE is neater than many IFs when one variable has several possible values.
- Use a WHILE loop if the code may need to run zero times.
- LENGTH, SUBSTRING, UCASE and LCASE work on strings.
- Parameters pass values into a procedure or function. There may be up to three.

**Worked example.** A ticket costs 500, or 300 for under-12s. INPUT Age; IF Age < 12 THEN; Price ← 300; ELSE; Price ← 500; ENDIF; OUTPUT Price.

**Mistakes to avoid:** calling a procedure as if it returned a value; using the variable name in quotation marks by mistake.

### 7 Arrays, files and databases

- Scores[3] means the item with index 3. Grid[2, 4] means row 2, column 4.
- To fill a 2D array use nested loops, one for rows and one for columns.
- Data in RAM is lost when a program ends. Data in a file is kept.
- In SQL, put text in quotation marks but not numbers.
- SUM adds values. COUNT counts records.

**Worked example.** Sales[1:7, 1:3] holds sales for 7 days in 3 shops. Total for shop 2: Total ← 0; FOR Day ← 1 TO 7; Total ← Total + Sales[Day, 2]; NEXT Day.

**Mistakes to avoid:** mixing up the index with the value stored; using COUNT to add up prices.

### 8 Boolean logic

- NOT has one input. The others have two in this syllabus.
- A small circle on the output of a gate shows NOT: NAND, NOR and NOT itself.
- Do what is in brackets first.
- To make an expression from a problem, write the condition for each 1 or 0 in words first.
- If a truth table has one row with X = 1, join the inputs for that row with AND, using NOT for each 0.

**Worked example.** Inputs A = 1 and B = 0 only give X = 1. So X = A AND (NOT B).

**Mistakes to avoid:** leaving out a row of the truth table; drawing one gate with three inputs.

## Topic tests

### Test 1: Data representation

| # | Question | Answer |
| --- | --- | --- |
| 1 | Convert 11100101 to denary and hexadecimal. | 229 and E5 |
| 2 | Convert 156 to 8-bit binary. | 10011100 |
| 3 | Convert 1AF from hexadecimal to denary. | 256 + 160 + 15 = 431 |
| 4 | Add 10110100 and 01110001 in an 8-bit register. What is the problem? | The answer is 100100101, which needs 9 bits (180 + 113 = 293). This is an overflow error |
| 5 | Show the result of a logical shift of 01101000 three places right, and say what it does to the value. | 00001101. It is divided by 8, from 104 to 13 |
| 6 | What denary number is the two’s complement integer 10011010? | −128 + 26 = −102 |
| 7 | A picture has 16 colours. What is the smallest colour depth? | 4 bits, because 2⁴ = 16 |
| 8 | An image is 512 by 256 pixels with 16-bit colour. Find the size in KiB. | 512 × 256 × 16 ÷ 8 ÷ 1024 = 256 KiB |
| 9 | How many MiB are there in 6144 KiB? | 6 MiB |
| 10 | Which type of compression would you use for a program file, and why? | Lossless. Every bit must be restored or the program will not run |

### Test 2: Data transmission and the internet

| # | Question | Answer |
| --- | --- | --- |
| 1 | Give two items of data found in a packet header. | Any two: destination address, packet number, originator’s address |
| 2 | State whether it is simplex, half-duplex or full-duplex: (a) keyboard to computer (b) a phone call. | (a) simplex (b) full-duplex |
| 3 | Even parity is used. What is the parity bit for 0110111? | 1, as there are five 1s |
| 4 | How does an echo check work, and what is its weakness? | The receiver sends the data back to be compared. If they differ, you cannot tell in which direction the error happened |
| 5 | Describe asymmetric encryption. | The public key encrypts the data. Only the matching private key, kept secret by the receiver, can decrypt it |
| 6 | What does a DNS server do? | It finds the IP address that matches the domain name in a URL |
| 7 | Name the protocol and the domain name in https://www.example.com/books.html | Protocol: https. Domain name: www.example.com |
| 8 | Name the threat: (a) files are locked until money is paid (b) software records your key presses. | (a) ransomware (b) spyware |
| 9 | Give two things a firewall does. | Any two: checks incoming and outgoing traffic, blocks traffic that breaks the rules, blocks certain sites or IP addresses, keeps a log |
| 10 | Why is two-step verification safer than a password alone? | A thief with the password would still need the code sent to another device |

### Test 3: Hardware

| # | Question | Answer |
| --- | --- | --- |
| 1 | Name the register that holds (a) the address of the next instruction (b) the result of a calculation. | (a) program counter (b) accumulator |
| 2 | Put in order: MDR to CIR, PC to MAR, memory to MDR. | PC to MAR, memory to MDR, MDR to CIR |
| 3 | What is an instruction set? | The list of all the commands a CPU can process, in machine code |
| 4 | Give two examples of embedded systems in a home. | Any two: microwave, washing machine, security alarm, smart thermostat |
| 5 | Name two output devices that would suit a cinema. | Any two: projector, speakers, LED display |
| 6 | Which sensors would you use in a smart farm to decide when to water? Give two. | Moisture and temperature (or humidity or light) |
| 7 | Compare a hard disk and an SSD for speed and for cost per gigabyte. | An SSD is faster. A hard disk costs less per gigabyte |
| 8 | Why does a computer need ROM? | It holds the start-up (boot) instructions, and keeps them when the power is off |
| 9 | How many bits are in an IPv6 address, and why was it introduced? | 128. There were not enough IPv4 addresses for all devices |
| 10 | What does a network interface card do, and what number is given to it when it is made? | It lets a device connect to a network. A MAC address |

### Test 4: Software and emerging technologies

| # | Question | Answer |
| --- | --- | --- |
| 1 | Name two examples of utility software. | Any two: antivirus, defragmenter, backup, file compression |
| 2 | Why must the operating system manage memory? | So that programs get the space they need and do not overwrite each other’s data |
| 3 | Is each a hardware or software interrupt? (a) a printer jam (b) two programs trying to use the same memory | (a) hardware (b) software |
| 4 | What is machine code? | Binary instructions that the CPU can carry out directly |
| 5 | Give two features of an IDE that help to find errors. | Any two: error diagnostics, run-time environment, translator, auto-correction |
| 6 | Why might a programmer use assembly language for a washing machine? | It can control the hardware directly and uses little memory |
| 7 | An automatic car park barrier uses a sensor, microprocessor and actuator. State the job of each. | The sensor detects the car. The microprocessor compares the data with stored values. The actuator lifts the barrier |
| 8 | Give one advantage and one disadvantage of automated systems in a nuclear power station. | Advantage: people are kept away from danger and it reacts quickly. Disadvantage: costly, or open to cyber attack |
| 9 | Name two places where robots are used other than in factories. | Any two: farms, surgery, homes, warehouses, space, entertainment |
| 10 | What is machine learning? | A program changes its own rules or data as it gets more examples, so it improves without being reprogrammed |

### Test 5: Algorithm design

| # | Question | Answer |
| --- | --- | --- |
| 1 | Name three ways to show the design of a solution. | Structure diagram, flowchart and pseudocode |
| 2 | Which flowchart symbol is used for (a) a decision (b) an input? | (a) diamond (b) parallelogram |
| 3 | Trace: T ← 0; N ← 5; WHILE N > 0 DO; T ← T + N; N ← N − 2; ENDWHILE; OUTPUT T. What is output? | 5 + 3 + 1 = 9 |
| 4 | Trace: FOR I ← 1 TO 3; FOR J ← 1 TO 2; OUTPUT I * J; NEXT J; NEXT I. Write all the output. | 1, 2, 2, 4, 3, 6 |
| 5 | Write the list 9, 2, 7, 5 after each full pass of an ascending bubble sort until it is sorted. | 2, 7, 5, 9 then 2, 5, 7, 9 |
| 6 | Names is an array of 50 names. Write pseudocode to search for the name in Target and output “Found” or “Not found”. | Found ← FALSE; FOR I ← 1 TO 50; IF Names[I] = Target THEN; Found ← TRUE; ENDIF; NEXT I; IF Found THEN; OUTPUT "Found"; ELSE; OUTPUT "Not found"; ENDIF |
| 7 | An ID must be two letters then four digits. Name the validation check. | Format check |
| 8 | Why can valid data still be wrong? Give an example. | It may be sensible but not true. For example, age 15 typed for a student who is 16 |
| 9 | A temperature must be from −10 to 50. Give the boundary test data at the top end, and the result expected for each. | 50 is accepted and 51 is rejected |
| 10 | This should find the largest of 10 positive numbers: Max ← 1000; FOR I ← 1 TO 10; INPUT N; IF N > Max THEN Max ← N; ENDIF; NEXT I. What is wrong? | Max starts too high, so no smaller number replaces it. Set it to 0, or to the first number |

### Test 6: Programming

| # | Question | Answer |
| --- | --- | --- |
| 1 | Write pseudocode to declare a constant called Rate with the value 0.15. | CONSTANT Rate ← 0.15 |
| 2 | Find 50 DIV 8, 50 MOD 8 and 2 ^ 5. | 6, 2 and 32 |
| 3 | Write a condition that is true when Age is from 13 to 19. | Age >= 13 AND Age <= 19 |
| 4 | Rewrite FOR I ← 1 TO 10; OUTPUT I; NEXT I as a WHILE loop. | I ← 1; WHILE I <= 10 DO; OUTPUT I; I ← I + 1; ENDWHILE |
| 5 | Code ← "PK4024". With the first character at position 1, give LENGTH(Code) and SUBSTRING(Code, 3, 4). | 6 and "4024" |
| 6 | Write pseudocode to change the text in City to capital letters. | City ← UCASE(City) |
| 7 | Write a CASE statement that outputs “Win”, “Draw” or “Loss” for a Result of 3, 1 or 0. | CASE OF Result; 3 : OUTPUT "Win"; 1 : OUTPUT "Draw"; 0 : OUTPUT "Loss"; ENDCASE |
| 8 | Explain the difference between a local and a global variable. | A local variable can be used only in the procedure or function where it is declared. A global variable can be used in the whole program |
| 9 | Write a procedure that takes a name and outputs “Salam” followed by the name. | PROCEDURE Greet(Name : STRING); OUTPUT "Salam ", Name; ENDPROCEDURE |
| 10 | Write pseudocode to keep asking for a password until it has 8 or more characters. | REPEAT; INPUT Password; UNTIL LENGTH(Password) >= 8 |

### Test 7: Arrays, files and databases

| # | Question | Answer |
| --- | --- | --- |
| 1 | DECLARE Temp : ARRAY[1:7] OF REAL. How many values can it hold, and of what type? | 7 real numbers |
| 2 | Write pseudocode to input 7 values into Temp. | FOR I ← 1 TO 7; INPUT Temp[I]; NEXT I |
| 3 | Temp holds the values. Write pseudocode to output the average. | Total ← 0; FOR I ← 1 TO 7; Total ← Total + Temp[I]; NEXT I; OUTPUT Total / 7 |
| 4 | Grid has 4 rows and 6 columns. How many times does the inner statement run when nested loops visit each item? | 24 |
| 5 | Write pseudocode to read one line from the file "Names.txt" into Line. | OPENFILE "Names.txt" FOR READ; READFILE "Names.txt", Line; CLOSEFILE "Names.txt" |
| 6 | In a table of library books, what is a record and what is a field? | A record is all the data about one book. A field is one item, such as Author |
| 7 | Why is a phone number stored as text? | It may start with 0 or contain +, and it is not used in calculations |
| 8 | Table STAFF has ID, Name, Dept and Salary. Write SQL to list the names in Sales who earn more than 50000. | SELECT Name FROM STAFF WHERE Dept = "Sales" AND Salary > 50000; |
| 9 | Write SQL to find the total salary of the whole table. | SELECT SUM(Salary) FROM STAFF; |
| 10 | Four staff are Ali 40000, Bano 70000, Chand 55000 and Dua 62000. What is output by SELECT Name FROM STAFF WHERE Salary > 50000 ORDER BY Salary ASCENDING; | Chand, Dua, Bano |

### Test 8: Boolean logic

| # | Question | Answer |
| --- | --- | --- |
| 1 | Which gate gives 0 only when both inputs are 1? | NAND |
| 2 | Which gate gives 1 when its inputs are different? | XOR |
| 3 | Complete the output of A NOR B for 00, 01, 10, 11. | 1, 0, 0, 0 |
| 4 | X = NOT (A OR B) is the same as which single gate? | NOR |
| 5 | X = (A AND B) XOR C. Find X when A = 1, B = 1, C = 1. | 1 XOR 1 = 0 |
| 6 | For X = (A AND B) XOR C, how many of the 8 rows give X = 1? | 4 |
| 7 | A lift moves (M = 1) if the door is closed (D = 1) and it is not overloaded (L = 0). Write the expression. | M = D AND (NOT L) |
| 8 | A lamp lights if switch A or switch B is on, but not both. Name the gate. | XOR |
| 9 | X is 1 only when A = 0, B = 1 and C = 1. Write an expression. | X = ((NOT A) AND B) AND C |
| 10 | Describe the circuit for X = (A NAND B) OR (NOT C) in words. | A and B go into a NAND gate. C goes into a NOT gate. The two outputs go into an OR gate, which gives X |

## Formula sheet

### Powers of 2

| Values | What they give |
| --- | --- |
| 2⁴ = 16, 2⁵ = 32, 2⁶ = 64 | Number of colours or values for 4, 5 and 6 bits |
| 2⁷ = 128, 2⁸ = 256, 2¹⁰ = 1024 | For 7, 8 and 10 bits |

### File sizes

| Formula | What it finds |
| --- | --- |
| width × height × colour depth / 8 | Image size in bytes |
| sample rate × resolution × seconds / 8 | Sound size in bytes |
| / 1024 | Bytes to KiB, KiB to MiB, MiB to GiB |

### Pseudocode

| Pseudocode | What it does |
| --- | --- |
| DECLARE X : INTEGER | Declare a variable |
| DECLARE A : ARRAY[1:10] OF STRING | Declare an array |
| PROCEDURE … ENDPROCEDURE, CALL | Define and use a procedure |
| FUNCTION … RETURNS … RETURN … ENDFUNCTION | Define a function |
| OPENFILE, READFILE, WRITEFILE, CLOSEFILE | File handling |

### Logic gates

| Gate | Output |
| --- | --- |
| AND | 1 if both are 1 |
| OR | 1 if at least one is 1 |
| XOR | 1 if they are different |
| NAND, NOR | The opposite of AND, and the opposite of OR |
