import re


def test_view_help_no_eval():
    """Test that view_help.php does not use eval() for code execution."""
    with open('vulnerabilities/view_help.php', 'r') as f:
        content = f.read()
        
        assert 'eval(' not in content, "view_help.php should not use eval()"


def test_view_help_has_allowlist():
    """Test that view_help.php validates input against allowlists."""
    with open('vulnerabilities/view_help.php', 'r') as f:
        content = f.read()
        
        assert '$valid_ids' in content, "view_help.php should define valid_ids allowlist"
        assert '$valid_locales' in content, "view_help.php should define valid_locales allowlist"
        assert 'in_array($id, $valid_ids, true)' in content, "view_help.php should validate id against allowlist"
        assert 'in_array($locale, $valid_locales, true)' in content, "view_help.php should validate locale against allowlist"


def test_view_help_uses_include():
    """Test that view_help.php uses include() instead of eval()."""
    with open('vulnerabilities/view_help.php', 'r') as f:
        content = f.read()
        
        assert 'include(' in content, "view_help.php should use include() for file inclusion"


def test_view_help_validates_file_exists():
    """Test that view_help.php checks if file exists before including."""
    with open('vulnerabilities/view_help.php', 'r') as f:
        content = f.read()
        
        assert 'file_exists(' in content, "view_help.php should check file existence before including"


def test_view_help_allowlist_completeness():
    """Test that the allowlist includes all known vulnerability modules."""
    expected_modules = [
        'api', 'authbypass', 'bac', 'brute', 'captcha', 'cryptography',
        'csp', 'csrf', 'exec', 'fi', 'javascript', 'open_redirect',
        'sqli', 'sqli_blind', 'upload', 'weak_id', 'xss_d', 'xss_r', 'xss_s'
    ]
    
    with open('vulnerabilities/view_help.php', 'r') as f:
        content = f.read()
        
        valid_ids_match = re.search(r'\$valid_ids\s*=\s*array\((.*?)\);', content, re.DOTALL)
        assert valid_ids_match, "Could not find valid_ids array definition"
        
        valid_ids_content = valid_ids_match.group(1)
        
        for module in expected_modules:
            assert f"'{module}'" in valid_ids_content, f"Module '{module}' should be in valid_ids allowlist"
