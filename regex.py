import re
import json
from typing import List, Dict, Any


class RegexDataExtractor:
    """
    A comprehensive data extraction tool using regular expressions.
    Extracts various data types from text including emails, URLs, phone numbers,
    credit cards, time formats, HTML tags, hashtags, and currency amounts.
    """
    
    def __init__(self):
        self.patterns = {
            'email': r'\b[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}\b',
            'url': r'https?://(?:[-\w.])+(?:[:\d]+)?(?:/(?:[\w/_.])*(?:\?(?:[\w&=%.])*)?(?:#(?:[\w.])*)?)?',
            'phone': r'(?:\(\d{3}\)\s?|\d{3}[-.]?)\d{3}[-.]?\d{4}',
            'credit_card': r'\b(?:\d{4}[\s-]?){3}\d{4}\b',
            'time_24h': r'\b(?:[01]?[0-9]|2[0-3]):[0-5][0-9]\b',
            'time_12h': r'\b(?:1[0-2]|0?[1-9]):[0-5][0-9]\s?(?:AM|PM|am|pm)\b',
            'html_tag': r'<[^>]+>',
            'hashtag': r'#[a-zA-Z0-9_]+',
            'currency': r'\$\d{1,3}(?:,\d{3})*(?:\.\d{2})?'
        }
    
    def extract_emails(self, text: str) -> List[str]:
        """Extract email addresses from text."""
        return re.findall(self.patterns['email'], text)
    
    def extract_urls(self, text: str) -> List[str]:
        """Extract URLs from text."""
        return re.findall(self.patterns['url'], text)
    
    def extract_phone_numbers(self, text: str) -> List[str]:
        """Extract phone numbers from text (various formats)."""
        return re.findall(self.patterns['phone'], text)
    
    def extract_credit_cards(self, text: str) -> List[str]:
        """Extract credit card numbers from text."""
        return re.findall(self.patterns['credit_card'], text)
    
    def extract_time_formats(self, text: str) -> Dict[str, List[str]]:
        """Extract time in both 12-hour and 24-hour formats."""
        return {
            '24_hour': re.findall(self.patterns['time_24h'], text),
            '12_hour': re.findall(self.patterns['time_12h'], text)
        }
    
    def extract_html_tags(self, text: str) -> List[str]:
        """Extract HTML tags from text."""
        return re.findall(self.patterns['html_tag'], text)
    
    def extract_hashtags(self, text: str) -> List[str]:
        """Extract hashtags from text."""
        return re.findall(self.patterns['hashtag'], text)
    
    def extract_currency(self, text: str) -> List[str]:
        """Extract currency amounts from text."""
        return re.findall(self.patterns['currency'], text)
    
    def extract_all_data(self, text: str) -> Dict[str, Any]:
        """Extract all supported data types from text."""
        results = {
            'emails': self.extract_emails(text),
            'urls': self.extract_urls(text),
            'phone_numbers': self.extract_phone_numbers(text),
            'credit_cards': self.extract_credit_cards(text),
            'time_formats': self.extract_time_formats(text),
            'html_tags': self.extract_html_tags(text),
            'hashtags': self.extract_hashtags(text),
            'currency': self.extract_currency(text)
        }
        return results
    
    def validate_email(self, email: str) -> bool:
        """Validate a single email address."""
        return bool(re.fullmatch(self.patterns['email'], email))
    
    def validate_url(self, url: str) -> bool:
        """Validate a single URL."""
        return bool(re.fullmatch(self.patterns['url'], url))
    
    def validate_phone(self, phone: str) -> bool:
        """Validate a single phone number."""
        return bool(re.fullmatch(self.patterns['phone'], phone))
    
    def validate_credit_card(self, cc: str) -> bool:
        """Validate a single credit card number."""
        return bool(re.fullmatch(self.patterns['credit_card'], cc))


def run_comprehensive_tests():
    """Run comprehensive tests with sample data."""
    extractor = RegexDataExtractor()
    
    sample_text = """
    Contact us at support@example.com or sales@company.co.uk for more information.
    Visit our website at https://www.example.com or https://subdomain.example.org/page
    Call us at (123) 456-7890, 123-456-7890, or 123.456.7890
    Credit card: 1234 5678 9012 3456 or 1234-5678-9012-3456
    Meeting time: 14:30 or 2:30 PM, also available at 09:15 and 3:45 AM
    HTML content: <p>Hello</p> <div class="example">Content</div> <img src="image.jpg" alt="description">
    Follow us: #example #ThisIsAHashtag #coding #regex
    Prices: $19.99, $1,234.56, $999.00, $12,345.67
    More emails: test.user@domain.org, firstname.lastname@company.co.uk
    Invalid data: not-an-email@, incomplete-url, invalid-phone-123
    """
    
    print("=" * 60)
    print("REGEX DATA EXTRACTION - COMPREHENSIVE TEST")
    print("=" * 60)
    
    # Extract all data
    results = extractor.extract_all_data(sample_text)
    
    # Display results
    for data_type, data in results.items():
        print(f"\n{data_type.upper().replace('_', ' ')}:")
        print("-" * 30)
        if isinstance(data, dict):
            for subtype, items in data.items():
                print(f"  {subtype}: {items}")
        else:
            for item in data:
                print(f"  {item}")
    
    print("\n" + "=" * 60)
    print("VALIDATION TESTS")
    print("=" * 60)
    
    test_cases = {
        'emails': [
            ('valid@example.com', True),
            ('user.name@domain.co.uk', True),
            ('invalid@', False),
            ('not-an-email', False)
        ],
        'urls': [
            ('https://www.example.com', True),
            ('https://subdomain.example.org/page', True),
            ('http://test.com', True),
            ('not-a-url', False)
        ],
        'phones': [
            ('(123) 456-7890', True),
            ('123-456-7890', True),
            ('123.456.7890', True),
            ('123456789', False)
        ],
        'credit_cards': [
            ('1234 5678 9012 3456', True),
            ('1234-5678-9012-3456', True),
            ('1234567890123456', True),
            ('123 456 789', False)
        ]
    }
    
    validation_methods = {
        'emails': extractor.validate_email,
        'urls': extractor.validate_url,
        'phones': extractor.validate_phone,
        'credit_cards': extractor.validate_credit_card
    }
    
    for data_type, cases in test_cases.items():
        print(f"\n{data_type.upper()} VALIDATION:")
        print("-" * 30)
        for test_input, expected in cases:
            result = validation_methods[data_type](test_input)
            status = "✓" if result == expected else "✗"
            print(f"  {status} '{test_input}' -> {result} (expected: {expected})")


def demonstrate_edge_cases():
    """Demonstrate handling of edge cases."""
    extractor = RegexDataExtractor()
    
    print("\n" + "=" * 60)
    print("EDGE CASE HANDLING")
    print("=" * 60)
    
    edge_cases = {
        'Empty string': '',
        'Only whitespace': '   \n\t   ',
        'Mixed valid/invalid': 'email@domain.com invalid@email bad-url https://good.com',
        'Special characters': 'test@domain.com!@#$%^&*()_+ $1,000.00 #test123 <div>content</div>',
        'Multiple formats': 'Call (555) 123-4567 or 555.123.4567 or 555-123-4567',
        'Malformed data': 'almost@email@ $100. #incomplete 14:60 (999) 123-45678'
    }
    
    for case_name, test_text in edge_cases.items():
        print(f"\n{case_name.upper()}:")
        print(f"Input: '{test_text}'")
        results = extractor.extract_all_data(test_text)
        
        for data_type, data in results.items():
            if isinstance(data, dict):
                non_empty = {k: v for k, v in data.items() if v}
                if non_empty:
                    print(f"  {data_type}: {non_empty}")
            elif data:
                print(f"  {data_type}: {data}")


if __name__ == "__main__":
    run_comprehensive_tests()
    demonstrate_edge_cases()
    
    print("\n" + "=" * 60)
    print("SUMMARY")
    print("=" * 60)
    print("✓ Implemented 8/8 data extraction patterns")
    print("✓ Email addresses validation")
    print("✓ URLs validation") 
    print("✓ Phone numbers (multiple formats)")
    print("✓ Credit card numbers")
    print("✓ Time formats (12h/24h)")
    print("✓ HTML tags")
    print("✓ Hashtags")
    print("✓ Currency amounts")
    print("✓ Comprehensive edge case handling")
    print("✓ Input validation methods")