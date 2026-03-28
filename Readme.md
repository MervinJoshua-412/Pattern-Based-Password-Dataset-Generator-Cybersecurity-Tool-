# 🔐 Password Toolkit (Pattern-Based Generator)

A cross-platform CLI tool for generating structured password datasets based on customizable patterns. Built for **cybersecurity research, testing, and educational purposes**.

---

## 🚀 Features

* 🔢 Multiple password structures:

  * words + numbers + special characters
  * words + special + numbers
  * numbers + words + special
  * special + words + numbers

* 🧠 Smart generation:

  * Word variations (lowercase, uppercase, capitalized)
  * Leetspeak transformation (e.g., a → @, e → 3)

* ⚙️ Flexible inputs:

  * Multiple words, numbers, and symbols
  * Option to use all special characters

* 📊 Controlled output:

  * Limit number of generated passwords
  * Prevents system overload

* 💾 Export support:

  * Save results to file

* 📈 Progress tracking:

  * Displays generation progress for large datasets

---

## 🛠️ Installation

### 1. Clone the repository

```
git clone https://github.com/your-username/password-toolkit.git
cd password-toolkit
```

### 2. Run the program

```
python main.py
```

(Use `python3` on Linux/macOS if needed)

---

## 🧪 Example Usage

```
Choose structure:
1. words + numbers + special
2. words + special + numbers
3. numbers + words + special
4. special + words + numbers

Enter choice: 1

Words: admin, root
Numbers: 123, 2024
Special: @, #

Generated Passwords:
admin123@
root2024#
...
```

---

## 📁 Sample Output

Check the `datasets/sample_output.txt` file for generated examples.

---

## ⚠️ Disclaimer

This tool is intended for:

* Cybersecurity research
* Password strength testing
* Educational purposes

❌ Do NOT use this tool for unauthorized access or illegal activities.

---

## 💡 Future Improvements

* CLI arguments support
* GUI interface
* Password strength analyzer
* Export to CSV/JSON
* Integration with security tools

---

## 👨‍💻 Author

MERVIN JOSHUA

---

## ⭐ Contribute

Pull requests are welcome! Feel free to improve features or fix bugs.
