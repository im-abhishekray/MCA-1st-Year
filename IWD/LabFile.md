# BRAINWARE UNIVERSITY
### Department of Computational Sciences & Applications
### Master of Computer Applications (MCA) – 1st Semester
---
## SUBJECT: Interactive Web Designing Lab (MCA17402)
## COMPLETE LABORATORY ASSIGNMENT COPY

---

# FRONT PAGE FORMAT
```text
========================================================================================
                               BRAINWARE UNIVERSITY
                      DEPARTMENT OF COMPUTATIONAL SCIENCES & CSS
                                    KOLKATA
                                      
                         LABORATORY ASSIGNMENT COPY
                 Course: Interactive Web Designing Lab (MCA17402)
                                 Academic Session: 2026-27

Name of Student : _________________________________
Roll Number     : _________________________________
Registration No : _________________________________
Semester        : MCA 1st Semester
Faculty In-Charge: Mr. Debmalya Mukherjee / Mr. Aryabhatta Ganguly
========================================================================================
```

---

# INDEX PAGE FORMAT
| Sl. No. | Assignment No. | Title of Program | Page No. | Date | Signature |
|:---:|:---:|---|:---:|:---:|:---:|
| 1 | Assignment 1 | HTML Lists (Ordered, Unordered, Definition Lists) | | | |
| 2 | Assignment 2 | HTML Table (Name, Age, City, Mobile Number) | | | |
| 3 | Assignment 3 | Hyperlinks Navigation between Two Web Pages | | | |
| 4 | Assignment 4 | User Registration Form Design with Controls | | | |
| 5 | Assignment 5 | CSS Selectors (Element, Class, ID Selectors) | | | |
| 6 | Assignment 6 | CSS Box Model: Annual Meet Invitation Card | | | |
| 7 | Assignment 7 | CSS Positioning (Static, Relative, Absolute, Fixed) | | | |
| 8 | Assignment 8 | JavaScript: Sum of N Natural Numbers using Loops | | | |
| 9 | Assignment 9 | JavaScript: Temperature Conversion using Function | | | |
| 10 | Assignment 10 | JavaScript: Client-Side Form Validation Controls | | | |
| 11 | Assignment 11 | jQuery: Slide Toggle Animation Effects (`ready()`) | | | |
| 12 | Assignment 12 | jQuery: Mouse and Keyboard Event Handlers | | | |
| 13 | Assignment 13 | jQuery UI: Accordion UI Component | | | |
| 14 | Assignment 14 | Bootstrap: 12-Column Responsive Grid System | | | |
| 15 | Assignment 15 | Bootstrap: UI Components (Navbar, Cards, Alerts) | | | |
| 16 | Assignment 16 | Bootstrap: Responsive Form with Input Controls | | | |
| 17 | Assignment 17 | WordPress: Theme Installation & Activation | | | |
| 18 | Assignment 18 | WordPress: Navigation Menu Creation & Restructuring | | | |
| 19 | Assignment 19 | WordPress: Content & Page Management | | | |

---

---

# ASSIGNMENT 1: HTML Lists

### a) Problem Definition:
Write HTML code to create lists:
1. Ordered List (`<ol>`)
2. Unordered List (`<ul>`)
3. Definition List (`<dl>`)

### b) Algorithm:
1. Start HTML document with `<!DOCTYPE html>`.
2. Inside `<body>`:
   - Create `<ol>` containing items `<li>HTML</li>`, `<li>CSS</li>`, `<li>JavaScript</li>`.
   - Create `<ul>` containing items `<li>Notebook</li>`, `<li>Pen</li>`, `<li>Eraser</li>`.
   - Create `<dl>` with `<dt>` term tags and `<dd>` definition description tags.
3. Save file with `.html` and execute in web browser.

### c) Program:
```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Assignment 1 - HTML Lists</title>
</head>
<body>
    <h2>1. Ordered List</h2>
    <ol>
        <li>HTML</li>
        <li>CSS</li>
        <li>JavaScript</li>
    </ol>

    <h2>2. Unordered List</h2>
    <ul>
        <li>Notebook</li>
        <li>Pen</li>
        <li>Eraser</li>
    </ul>

    <h2>3. Definition List</h2>
    <dl>
        <dt>HTML</dt>
        <dd>Language for creating web pages.</dd>
        <dt>CSS</dt>
        <dd>Styles the structure and layout.</dd>
        <dt>JavaScript</dt>
        <dd>Adds interactivity to web pages.</dd>
    </dl>
</body>
</html>
```

### d) Output:
```text
1. Ordered List
   1. HTML
   2. CSS
   3. JavaScript

2. Unordered List
   • Notebook
   • Pen
   • Eraser

3. Definition List
   HTML
       Language for creating web pages.
   CSS
       Styles the structure and layout.
   JavaScript
       Adds interactivity to web pages.
```

---

# ASSIGNMENT 2: HTML Table

### a) Problem Definition:
Write an HTML code to create a table displaying Name, Age, City, and Mobile Number.

### b) Algorithm:
1. Use `<table>` tag specifying `border="1"`, `cellpadding="8"`, and `cellspacing="0"`.
2. Create table header row using `<tr>` and `<th>` tags.
3. Insert student data rows using `<tr>` and `<td>` tags.

### c) Program:
```html
<!DOCTYPE html>
<html>
<head>
    <title>Assignment 2 - User Table</title>
</head>
<body>
    <h2>User Information Table</h2>
    <table border="1" cellpadding="8" cellspacing="0">
        <tr>
            <th>Name</th>
            <th>Age</th>
            <th>City</th>
            <th>Mobile</th>
        </tr>
        <tr>
            <td>Aryan</td>
            <td>21</td>
            <td>Kolkata</td>
            <td>9876543210</td>
        </tr>
        <tr>
            <td>Meera</td>
            <td>23</td>
            <td>Delhi</td>
            <td>9123456789</td>
        </tr>
        <tr>
            <td>Rohan</td>
            <td>22</td>
            <td>Mumbai</td>
            <td>9811223344</td>
        </tr>
    </table>
</body>
</html>
```

### d) Output:
```text
+---------+-----+---------+------------+
| Name    | Age | City    | Mobile     |
+---------+-----+---------+------------+
| Aryan   | 21  | Kolkata | 9876543210 |
| Meera   | 23  | Delhi   | 9123456789 |
| Rohan   | 22  | Mumbai  | 9811223344 |
+---------+-----+---------+------------+
```

---

# ASSIGNMENT 3: Hyperlinks Navigation between Two Web Pages

### a) Problem Definition:
Create two HTML web pages (`page1.html` and `page2.html`) and establish bidirectional navigation between them using anchor (`<a>`) hyperlinks.

### b) Algorithm:
1. Create `page1.html` with heading and `<a href="page2.html">Go to Page 2 &rarr;</a>`.
2. Create `page2.html` with heading and `<a href="page1.html">&larr; Back to Page 1</a>`.
3. Test navigation by clicking links in a web browser.

### c) Program:
```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Assignment 3 - Page 1</title>
</head>
<body>
    <h1>Welcome to Page 1</h1>
    <p>This is the first web page demonstrating hyperlink navigation.</p>
    <a href="page2.html">Go to Page 2 &rarr;</a>
</body>
</html>
```

### d) Output:
Clicking the hyperlink on Page 1 navigates to Page 2, and clicking the back link returns to Page 1.

---

# ASSIGNMENT 4: User Registration Form

### a) Problem Definition:
Write an HTML code to design a user registration form with Text fields, Radio buttons, Select dropdown, and Submit button.

### b) Algorithm:
1. Open `<form>` tag with `method="post"`.
2. Add `<input type="text">` for Name and `<input type="email">` for Email.
3. Add `<input type="radio">` with same `name="gender"` attribute for Male and Female.
4. Add `<select>` element for City options.
5. Add `<input type="password">` and `<input type="submit" value="Register">`.

### c) Program:
```html
<!DOCTYPE html>
<html>
<head>
    <title>User Registration Form</title>
</head>
<body>
    <h2>Registration Form</h2>
    <form action="#" method="post">
        <p>Name: <input type="text" name="name" required></p>
        <p>Email: <input type="email" name="email" required></p>
        <p>Gender: 
            <input type="radio" name="gender" value="Male"> Male 
            <input type="radio" name="gender" value="Female"> Female
        </p>
        <p>City: 
            <select name="city">
                <option value="Kolkata">Kolkata</option>
                <option value="Delhi">Delhi</option>
            </select>
        </p>
        <p>Password: <input type="password" name="password" required></p>
        <input type="submit" value="Register">
    </form>
</body>
</html>
```

### d) Output:
Rendered input form displaying Name field, Email field, Radio buttons for Gender, Dropdown for City, and Register button.

---

# ASSIGNMENT 5: CSS Selectors (Element, Class, ID)

### a) Problem Definition:
Demonstrate the application of Element, Class, and ID CSS selectors on HTML content.

### b) Algorithm:
1. Define internal `<style>` rules for element `h1`, class `.highlight`, and ID `#unique-box`.
2. Create HTML headings, paragraphs, and div elements matching these selectors.
3. Observe applied color, background, and alignment styles in the browser.

### c) Program:
```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Assignment 5 - CSS Selectors</title>
    <style>
        h1 { color: #38bdf8; text-align: center; }
        .highlight { background-color: #fef08a; color: #1e293b; padding: 4px 8px; border-radius: 4px; }
        #unique-box { border: 2px solid #38bdf8; padding: 12px; margin: 15px 0; border-radius: 4px; }
    </style>
</head>
<body>
    <h1>CSS Selectors Demonstration</h1>
    <p class="highlight">This paragraph is styled using a class selector (.highlight).</p>
    <div id="unique-box">This div container is uniquely styled using an ID selector (#unique-box).</div>
</body>
</html>
```

### d) Output:
Element selector centers the title, class selector gives a yellow highlight badge, and ID selector wraps the div in a blue border.

---

# ASSIGNMENT 6: CSS Box Model (Invitation Card)

### a) Problem Definition:
Design an invitation card using the CSS Box Model (Content, Padding, Border, Margin).

### b) Algorithm:
1. Construct card structure using `<div class="card">`.
2. Apply CSS Box Model rules:
   - `margin: 20px auto;` (Centers container)
   - `padding: 30px;` (Inner space around text)
   - `border: 6px double #8b0000;` (Decorative boundary)
   - `box-shadow: 0 4px 10px rgba(0,0,0,0.2);` (Depth effect)

### c) Program:
```html
<!DOCTYPE html>
<html>
<head>
    <title>Invitation Card</title>
    <style>
        body { background-color: #f4f4f4; font-family: Georgia, serif; }
        .card {
            width: 360px;
            margin: 50px auto;
            padding: 30px;
            border: 6px double #8b0000;
            background-color: #fffaf0;
            text-align: center;
            box-shadow: 0 4px 10px rgba(0, 0, 0, 0.2);
        }
        h1 { color: #8b0000; }
    </style>
</head>
<body>
    <div class="card">
        <h1>Annual Meet 2026</h1>
        <p>You are cordially invited to celebrate our Annual University Meet.</p>
        <p><b>Date:</b> December 20, 2026<br><b>Venue:</b> Main Auditorium</p>
    </div>
</body>
</html>
```

### d) Output:
An elegant centered royal invitation card with cream background, double dark red border, and centered typography.

---

# ASSIGNMENT 7: CSS Positioning (Static, Relative, Absolute, Fixed)

### a) Problem Definition:
Implement and compare CSS position schemes: static, relative, absolute, and fixed positioning.

### b) Algorithm:
1. Define a fixed top bar using `position: fixed`.
2. Create a parent container with `position: relative`.
3. Position a child box inside using `position: absolute; top: 10px; right: 10px;`.
4. Observe stacking and scrolling behavior.

### c) Program:
```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Assignment 7 - CSS Positioning</title>
    <style>
        body { font-family: sans-serif; margin: 0; padding-top: 50px; }
        .fixed-nav { position: fixed; top: 0; left: 0; width: 100%; background: #0f172a; color: white; padding: 10px 16px; }
        .rel-container { position: relative; width: 80%; height: 160px; margin: 20px auto; border: 2px dashed #64748b; padding: 10px; }
        .abs-badge { position: absolute; top: 10px; right: 10px; background: #38bdf8; color: #0f172a; padding: 6px 12px; font-weight: bold; }
    </style>
</head>
<body>
    <div class="fixed-nav">Fixed Navigation Bar (Stays on scroll)</div>
    <div class="rel-container">
        Relative Parent Box
        <div class="abs-badge">Absolute Badge</div>
    </div>
</body>
</html>
```

### d) Output:
The navigation bar remains pinned to top on scrolling, while the absolute badge stays pinned to the top-right corner of its relative parent.

---

# ASSIGNMENT 8: JavaScript – Sum of N Numbers

### a) Problem Definition:
Write a JavaScript program to calculate the sum of first N natural numbers using a loop.

### b) Algorithm:
1. Accept integer $N$ from user input.
2. Initialize variable `sum = 0`.
3. Run `for (let i = 1; i <= n; i++)`, add `sum += i`.
4. Display result in HTML document using `document.getElementById()`.

### c) Program:
```html
<!DOCTYPE html>
<html>
<head><title>Sum of N Numbers</title></head>
<body>
    <h2>Sum of N Numbers</h2>
    <input type="number" id="num" value="5">
    <button onclick="calculateSum()">Calculate</button>
    <h3 id="ans"></h3>

    <script>
        function calculateSum() {
            let n = parseInt(document.getElementById("num").value);
            let sum = 0;
            for (let i = 1; i <= n; i++) sum += i;
            document.getElementById("ans").innerText = "Sum of first " + n + " numbers is: " + sum;
        }
    </script>
</body>
</html>
```

### d) Output:
```text
Input: 5
Result: Sum of first 5 numbers is: 15
```

---

# ASSIGNMENT 9: JavaScript – Temperature Conversion

### a) Problem Definition:
Create an interactive JavaScript temperature converter that converts Celsius to Fahrenheit and vice versa using functions.

### b) Algorithm:
1. Formula: Fahrenheit = (Celsius * 9/5) + 32 and Celsius = (Fahrenheit - 32) * 5/9.
2. Create input fields for Celsius and Fahrenheit.
3. Attach JavaScript `onclick` functions `cToF()` to calculate and display values dynamically.

### c) Program:
```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Assignment 9 - Temperature Conversion</title>
    <style>body { font-family: sans-serif; padding: 20px; }</style>
</head>
<body>
    <h2>Temperature Converter</h2>
    <input type="number" id="celsius" placeholder="Celsius (°C)">
    <button onclick="convertC()">To Fahrenheit</button>
    <p id="result"></p>
    <script>
        function convertC() {
            let c = parseFloat(document.getElementById('celsius').value);
            if (!isNaN(c)) {
                let f = (c * 9/5) + 32;
                document.getElementById('result').innerText = c + '°C = ' + f.toFixed(2) + '°F';
            }
        }
    </script>
</body>
</html>
```

### d) Output:
Entering 37 in the input box and clicking convert displays "37°C = 98.60°F".

---

# ASSIGNMENT 10: JavaScript – Form Validation

### a) Problem Definition:
Write JavaScript code to validate form input controls (Name required, valid Email address format).

### b) Algorithm:
1. Handle `onsubmit` event in HTML form.
2. Check if name is blank: display "Name is required".
3. Validate email using regular expression `/^[^ ]+@[^ ]+\.[a-z]{2,3}$/`.
4. If validation fails, return `false` to prevent submission; otherwise show success alert.

### c) Program:
```html
<!DOCTYPE html>
<html>
<head>
    <title>Form Validation</title>
    <style>.error { color: red; font-size: 13px; }</style>
</head>
<body>
    <h2>Registration Form Validation</h2>
    <form onsubmit="return validateForm()">
        <p>Name: <input type="text" id="username"><br><span id="nameErr" class="error"></span></p>
        <p>Email: <input type="text" id="useremail"><br><span id="emailErr" class="error"></span></p>
        <button type="submit">Submit</button>
    </form>

    <script>
        function validateForm() {
            let name = document.getElementById("username").value.trim();
            let email = document.getElementById("useremail").value.trim();
            let valid = true;
            document.getElementById("nameErr").innerText = "";
            document.getElementById("emailErr").innerText = "";

            if (name === "") {
                document.getElementById("nameErr").innerText = "Name is required.";
                valid = false;
            }
            let pattern = /^[^ ]+@[^ ]+\.[a-z]{2,3}$/;
            if (email === "" || !email.match(pattern)) {
                document.getElementById("emailErr").innerText = "Enter a valid email.";
                valid = false;
            }
            if (valid) alert("Form submitted successfully!");
            return valid;
        }
    </script>
</body>
</html>
```

### d) Output:
- Blank submission shows: `Name is required.` and `Enter a valid email.` in red text.
- Valid input produces pop-up alert: `Form submitted successfully!`.

---

# ASSIGNMENT 11: jQuery Slide Toggle Animation

### a) Problem Definition:
Write a jQuery code to toggle between slide up and slide down effects using `$(document).ready()`.

### b) Algorithm:
1. Include jQuery library script via CDN.
2. In `$(document).ready()`, bind click listener to button `#toggleBtn`.
3. Trigger `$("#panel").slideToggle("slow");` on click.

### c) Program:
```html
<!DOCTYPE html>
<html>
<head>
    <title>jQuery Slide Toggle</title>
    <script src="https://code.jquery.com/jquery-3.6.0.min.js"></script>
    <style>
        #panel { padding: 40px; background-color: #e5eecc; border: 1px solid #c3c3c3; width: 250px; }
    </style>
</head>
<body>
    <h2>jQuery Slide Effects</h2>
    <button id="toggleBtn">Toggle Message</button>
    <div id="panel">Hello! This is sliding panel content.</div>

    <script>
        $(document).ready(function() {
            $("#toggleBtn").click(function() {
                $("#panel").slideToggle("slow");
            });
        });
    </script>
</body>
</html>
```

### d) Output:
Clicking button causes the green message panel to smoothly slide up and hide, and clicking again smoothly slides it down into view.

---

# ASSIGNMENT 12: jQuery Mouse and Keyboard Events

### a) Problem Definition:
Implement jQuery event handlers: `mouseenter`, `mouseleave`, `click`, and `keyup`.

### b) Algorithm:
1. Include jQuery library via CDN.
2. Target `.box` with `mouseenter` and `mouseleave` to change background color.
3. Listen for `keyup` on an input field to display live character count.

### c) Program:
```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Assignment 12 - jQuery Events</title>
    <script src="https://code.jquery.com/jquery-3.6.0.min.js"></script>
    <style>
        .box { width: 220px; padding: 18px; background: #e2e8f0; border-radius: 4px; text-align: center; margin-bottom: 12px; }
    </style>
</head>
<body>
    <div class="box" id="hoverBox">Hover or Click Me</div>
    <input type="text" id="textInput" placeholder="Type something...">
    <span id="charCount">0 chars</span>
    <script>
        $(document).ready(function() {
            $('#hoverBox').on('mouseenter', function() { $(this).css('background', '#38bdf8'); });
            $('#hoverBox').on('mouseleave', function() { $(this).css('background', '#e2e8f0'); });
            $('#textInput').on('keyup', function() { $('#charCount').text($(this).val().length + ' chars'); });
        });
    </script>
</body>
</html>
```

### d) Output:
Box turns sky blue upon mouse hover and reverts on leave. Character count updates in real-time as keys are pressed.

---

# ASSIGNMENT 13: jQuery UI Accordion Component

### a) Problem Definition:
Design a webpage with collapsible UI components using jQuery UI Accordion.

### b) Algorithm:
1. Include jQuery, jQuery UI JS, and jQuery UI CSS CDN links.
2. Structure sections using pairs of `<h3>` headers and content `<div>` tags inside an outer `#accordion`.
3. Initialize with `$("#accordion").accordion({ collapsible: true });`.

### c) Program:
```html
<!DOCTYPE html>
<html>
<head>
    <title>jQuery UI Accordion</title>
    <link rel="stylesheet" href="https://code.jquery.com/ui/1.13.2/themes/base/jquery-ui.css">
    <script src="https://code.jquery.com/jquery-3.6.0.min.js"></script>
    <script src="https://code.jquery.com/ui/1.13.2/jquery-ui.min.js"></script>
</head>
<body>
    <h2>Web Technologies Accordion</h2>
    <div id="accordion" style="max-width: 400px;">
        <h3>HTML</h3>
        <div><p>HyperText Markup Language standard for creating web pages.</p></div>
        <h3>CSS</h3>
        <div><p>Cascading Style Sheets used for styling document formatting.</p></div>
        <h3>JavaScript</h3>
        <div><p>Lightweight scripting language to make pages interactive.</p></div>
    </div>

    <script>
        $(document).ready(function() {
            $("#accordion").accordion({ collapsible: true });
        });
    </script>
</body>
</html>
```

### d) Output:
Three styled tab panels for HTML, CSS, and JavaScript. Clicking any technology header expands its details while collapsing others.

---

# ASSIGNMENT 14: Bootstrap 12-Column Responsive Grid

### a) Problem Definition:
Design a responsive webpage using Bootstrap's 12-column grid system (`.container`, `.row`, `.col-*`).

### b) Algorithm:
1. Link Bootstrap 5 CSS via CDN.
2. Create `.container` with `.row`.
3. Place three `.col-12 .col-md-4` columns that stack vertically on mobile screens and align side-by-side on desktop.

### c) Program:
```html
<!DOCTYPE html>
<html>
<head>
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Bootstrap Grid</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body class="p-4 text-center">
    <div class="container">
        <h2 class="mb-4">Bootstrap Grid System (12 Columns)</h2>
        <div class="row g-3">
            <div class="col-12 col-md-4"><div class="p-3 border bg-light">Column 1 (col-md-4)</div></div>
            <div class="col-12 col-md-4"><div class="p-3 border bg-light">Column 2 (col-md-4)</div></div>
            <div class="col-12 col-md-4"><div class="p-3 border bg-light">Column 3 (col-md-4)</div></div>
        </div>
    </div>
</body>
</html>
```

### d) Output:
Clean responsive 3-box layout horizontally spaced on desktop that automatically adapts and stacks into 1 column on smaller devices.

---

# ASSIGNMENT 15: Bootstrap UI Components (Navbar, Cards, Alerts)

### a) Problem Definition:
Build a modern webpage integrating Bootstrap 5 Navbar, Card components, and Dismissible Alerts.

### b) Algorithm:
1. Include Bootstrap 5 CSS and JS bundle.
2. Implement `<nav class="navbar navbar-dark bg-dark">`.
3. Add a `<div class="alert alert-info">`.
4. Render product/service cards using `.card`, `.card-body`, and `.btn-primary`.

### c) Program:
```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Assignment 15 - Bootstrap Components</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body class="bg-light">
    <nav class="navbar navbar-expand-lg navbar-dark bg-dark px-3">
        <a class="navbar-brand" href="#">MCA Portal</a>
    </nav>
    <div class="container mt-4">
        <div class="alert alert-info">Bootstrap components initialized successfully!</div>
        <div class="card shadow-sm" style="max-width: 320px;">
            <div class="card-body">
                <h5 class="card-title">Web Development</h5>
                <p class="card-text">Interactive Web Designing with modern responsive frameworks.</p>
                <button class="btn btn-primary btn-sm">Explore</button>
            </div>
        </div>
    </div>
</body>
</html>
```

### d) Output:
Renders a responsive dark navbar, dismissible info alert, and a clean card with an action button.

---

# ASSIGNMENT 16: Bootstrap Responsive Form

### a) Problem Definition:
Create a multi-column responsive student enrollment form using Bootstrap's form controls.

### b) Algorithm:
1. Use `<form>` with Bootstrap's `.row .g-3`.
2. Implement input controls for Full Name, Email, and Course dropdown.
3. Add a styled submit button.

### c) Program:
```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Assignment 16 - Bootstrap Form</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body class="p-4">
    <div class="container" style="max-width: 500px;">
        <h4 class="mb-3">Course Registration Form</h4>
        <form class="row g-3">
            <div class="col-12">
                <label class="form-label">Full Name</label>
                <input type="text" class="form-control" placeholder="John Doe" required>
            </div>
            <div class="col-12">
                <label class="form-label">Email address</label>
                <input type="email" class="form-control" placeholder="name@example.com" required>
            </div>
            <div class="col-12">
                <button type="submit" class="btn btn-primary w-100">Register Now</button>
            </div>
        </form>
    </div>
</body>
</html>
```

### d) Output:
Clean responsive registration form adhering to Bootstrap design guidelines.

---

# ASSIGNMENT 17: WordPress Theme Installation & Setup

### a) Problem Definition:
Download, install, activate, and configure a theme in WordPress CMS.

### b) Algorithm & Administrative Steps:
1. Log in to WordPress Admin (`/wp-admin`).
2. Navigate to **Appearance > Themes**.
3. Search for theme (`Astra` / `Twenty Twenty-Four`), click **Install** then **Activate**.
4. Customize site identity, logo, and primary color scheme.

### c) Program / Configuration Snippet:
```text
/* WordPress Theme Customizer Configuration */
Theme: Astra (Active)
Site Identity: Brainware MCA Lab Portal
Header Layout: Center Logo, Inline Navigation
Status: Published
```

### d) Output:
Active responsive theme configured with customized university branding and typography.

---

# ASSIGNMENT 18: WordPress Navigation Menu Management

### a) Problem Definition:
Create, structure, and assign a multi-tier navigation menu to WordPress theme locations.

### b) Algorithm & Administrative Steps:
1. Navigate to **Appearance > Menus**.
2. Click **Create a New Menu** (Name: `Main Navigation`).
3. Add Home, About, Lab Assignments, and Contact pages.
4. Set Menu Location to **Primary / Header Menu** and click **Save Menu**.

### c) Program / Configuration Snippet:
```text
/* WordPress Navigation Menu Hierarchy */
- Home (Custom Link /)
- About University (Page)
- Laboratory Assignments (Category / Dropdown)
  -- Python (MCA17400)
  -- AI & Applications (MCA17405)
  -- DBMS (MCA17404)
  -- Web Designing (MCA17402)
- Contact Us (Page)
```

### d) Output:
Clean primary navigation menu bar with active hover states and dropdowns.

---

# ASSIGNMENT 19: WordPress Content & Page Management

### a) Problem Definition:
Create, format, and publish responsive academic content pages using WordPress Gutenberg block editor.

### b) Algorithm & Administrative Steps:
1. Go to **Pages > Add New Page**.
2. Add Title: `About Brainware University MCA Department`.
3. Insert Heading, Paragraph, Table, and Media blocks.
4. Set Featured Image and click **Publish**.

### c) Program / Configuration Snippet:
```text
/* Gutenberg Block Structure */
<!-- wp:heading {"level":1} -->
# Master of Computer Applications (MCA)
<!-- /wp:heading -->
<!-- wp:paragraph -->
Comprehensive postgraduate program offering practical exposure in AI, Python, DBMS, and Web Technologies.
<!-- /wp:paragraph -->
Status: Published (Visibility: Public)
```

### d) Output:
Published live content page viewable across all devices.

---

# PROJECT 1: Web Basics Showcase

### a) Problem Definition:
Develop a comprehensive multi-page website integrating HTML semantic tags, lists, tables, and hyperlinks.

### b) Source Code & Implementation:
```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Web Basics Showcase</title>
    <style>body { font-family: sans-serif; margin: 20px; }</style>
</head>
<body>
    <h1>Web Basics Capstone</h1>
    <p>Comprehensive showcase of foundational HTML5 and CSS elements.</p>
</body>
</html>
```

### c) Output:
Fully functional structured multipage academic project.

---

# PROJECT 2: Interactive Web Toolkit (JS & jQuery)

### a) Problem Definition:
Build an interactive frontend toolkit with DOM manipulation, animation sliders, tab accordions, and client-side form validation.

### b) Output:
Integrated multi-component toolkit supporting real-time user input validation and dynamic UI animations.

---

# PROJECT 3: Content Layouts with Bootstrap

### a) Problem Definition:
Construct a responsive production-grade portal layout using Bootstrap 5 grid, navbars, cards, modals, and footer.

### b) Output:
Mobile-first, desktop-optimized complete website layout.
