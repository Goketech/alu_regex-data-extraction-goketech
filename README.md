# ALU Regex Data Extraction Tool

A comprehensive Python-based data extraction tool that uses regular expressions to identify and extract various types of structured data from text. Built as part of the ALU Regex Onboarding Hackathon.

## 🚀 Project Overview

This tool is designed for a web application that aggregates data from across the web. It extracts 8 different types of structured data from hundreds of thousands of text pages using the power of regular expressions.

### Supported Data Types

1. **Email Addresses** 📧
   - `user@example.com`
   - `firstname.lastname@company.co.uk`

2. **URLs** 🌐
   - `https://www.example.com`
   - `https://subdomain.example.org/page`

3. **Phone Numbers** 📞 (Multiple formats)
   - `(123) 456-7890`
   - `123-456-7890`
   - `123.456.7890`

4. **Credit Card Numbers** 💳
   - `1234 5678 9012 3456`
   - `1234-5678-9012-3456`

5. **Time Formats** ⏰
   - `14:30` (24-hour format)
   - `2:30 PM` (12-hour format)

6. **HTML Tags** 🏷️
   - `<p>`, `<div class="example">`, `<img src="image.jpg" alt="description">`

7. **Hashtags** #️⃣
   - `#example`, `#ThisIsAHashtag`

8. **Currency Amounts** 💰
   - `$19.99`, `$1,234.56`

## 🛠️ Installation & Setup

### Prerequisites
- Python 3.7 or higher
- Git

### Installation Steps

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/alu_regex-data-extraction-{YourUsername}.git
cd alu_regex-data-extraction-{YourUsername}
```

2. **Create a virtual environment (recommended)**
```bash
python -m venv regex_env
source regex_env/bin/activate  # On Windows: regex_env\Scripts\activate
```

## 🎯 Usage

### Basic Usage

```python
from regex import RegexDataExtractor

# Create an instance
extractor = RegexDataExtractor()

# Sample text
text = """
Contact us at support@example.com or call (123) 456-7890
Visit https://www.example.com for more info
Meeting at 2:30 PM, price is $19.99
"""

# Extract all data types
results = extractor.extract_all_data(text)
print(results)

# Extract specific data types
emails = extractor.extract_emails(text)
phones = extractor.extract_phone_numbers(text)
currencies = extractor.extract_currency(text)
```

### Running Tests

Execute the comprehensive test suite:

```bash
python regex.py
```

This will run:
- ✅ Data extraction tests
- ✅ Validation tests  
- ✅ Edge case handling
- ✅ Performance demonstrations

## 📋 Features

### Core Functionality
- **Multi-pattern extraction**: Extract 8 different data types simultaneously
- **Individual extractors**: Use specific methods for targeted extraction
- **Validation methods**: Verify extracted data integrity
- **Edge case handling**: Robust handling of malformed or incomplete data

### Advanced Features
- **Flexible input handling**: Works with strings of any length
- **Multiple format support**: Handles various formatting styles for each data type
- **Clean output**: Returns structured, easy-to-process results
- **Comprehensive testing**: Extensive test coverage with sample data

## 🧪 Test Cases

### Sample Input
```
Contact us at support@example.com or sales@company.co.uk
Visit https://www.example.com or https://subdomain.example.org/page
Call (123) 456-7890, 123-456-7890, or 123.456.7890
Credit card: 1234 5678 9012 3456 or 1234-5678-9012-3456
Meeting: 14:30 or 2:30 PM
HTML: <p>Hello</p> <div class="example">Content</div>
Tags: #example #ThisIsAHashtag
Prices: $19.99, $1,234.56
```

### Expected Output
```python
{
    'emails': ['support@example.com', 'sales@company.co.uk'],
    'urls': ['https://www.example.com', 'https://subdomain.example.org/page'],
    'phone_numbers': ['(123) 456-7890', '123-456-7890', '123.456.7890'],
    'credit_cards': ['1234 5678 9012 3456', '1234-5678-9012-3456'],
    'time_formats': {
        '24_hour': ['14:30'],
        '12_hour': ['2:30 PM']
    },
    'html_tags': ['<p>', '</p>', '<div class="example">', '</div>'],
    'hashtags': ['#example', '#ThisIsAHashtag'],
    'currency': ['$19.99', '$1,234.56']
}
```

## 🔍 Regex Patterns

| Data Type | Pattern | Description |
|-----------|---------|-------------|
| Email | `\b[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}\b` | Matches standard email formats |
| URL | `https?://(?:[-\w.])+(?:[:\d]+)?(?:/(?:[\w/_.])*(?:\?(?:[\w&=%.])*)?(?:#(?:[\w.])*)?)?` | Matches HTTP/HTTPS URLs |
| Phone | `(?:\(\d{3}\)\s?\|\d{3}[-.]?)\d{3}[-.]?\d{4}` | Matches US phone number formats |
| Credit Card | `\b(?:\d{4}[\s-]?){3}\d{4}\b` | Matches 16-digit card numbers |
| Time 24h | `\b(?:[01]?[0-9]\|2[0-3]):[0-5][0-9]\b` | Matches 24-hour time format |
| Time 12h | `\b(?:1[0-2]\|0?[1-9]):[0-5][0-9]\s?(?:AM\|PM\|am\|pm)\b` | Matches 12-hour time format |
| HTML Tag | `<[^>]+>` | Matches HTML tags |
| Hashtag | `#[a-zA-Z0-9_]+` | Matches hashtags |
| Currency | `\$\d{1,3}(?:,\d{3})*(?:\.\d{2})?` | Matches USD currency amounts |

## 🚀 Performance & Edge Cases

The tool handles various edge cases:

- **Empty strings**: Returns empty results gracefully
- **Malformed data**: Ignores invalid patterns without errors  
- **Mixed content**: Extracts valid data while ignoring invalid entries
- **Special characters**: Handles text with special symbols correctly
- **Large inputs**: Efficiently processes large text volumes

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👨‍💻 Author

**Modupe Akanni** - ALU Student
- GitHub: [@goketech](https://github.com/goketech)
- Email: m.akanni@alustudent.com

## 🙏 Acknowledgments

- African Leadership University for the comprehensive curriculum
- Regex community for pattern inspiration
- Fellow ALU students for collaborative learning

---

**Project Status**: ✅ Complete - All 8 data extraction patterns implemented with comprehensive testing and edge case handling.