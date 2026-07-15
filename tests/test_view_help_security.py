import os
import re


def test_view_help_no_eval():
    """
    Test that view_help.php does not use eval() function which is vulnerable
    to code injection attacks.
    """
    file_path = "vulnerabilities/view_help.php"
    
    assert os.path.exists(file_path), f"File {file_path} does not exist"
    
    with open(file_path, 'r') as f:
        content = f.read()
    
    # Check that eval() is not used in the file
    eval_pattern = r'\beval\s*\('
    eval_matches = re.findall(eval_pattern, content)
    
    assert len(eval_matches) == 0, \
        f"Found {len(eval_matches)} eval() call(s) in {file_path}. " \
        "eval() is vulnerable to code injection and should be replaced with include()."


def test_view_help_uses_include():
    """
    Test that view_help.php uses include() instead of eval() for loading
    help files.
    """
    file_path = "vulnerabilities/view_help.php"
    
    assert os.path.exists(file_path), f"File {file_path} does not exist"
    
    with open(file_path, 'r') as f:
        content = f.read()
    
    # Check that include() is used
    include_pattern = r'\binclude\s*\('
    include_matches = re.findall(include_pattern, content)
    
    assert len(include_matches) >= 2, \
        f"Expected at least 2 include() calls in {file_path}, found {len(include_matches)}. " \
        "The file should use include() for both locale branches."


def test_view_help_file_exists_check():
    """
    Test that view_help.php checks file existence before including files
    to prevent path traversal issues.
    """
    file_path = "vulnerabilities/view_help.php"
    
    assert os.path.exists(file_path), f"File {file_path} does not exist"
    
    with open(file_path, 'r') as f:
        content = f.read()
    
    # Check that file_exists() is used before include()
    file_exists_pattern = r'\bfile_exists\s*\('
    file_exists_matches = re.findall(file_exists_pattern, content)
    
    assert len(file_exists_matches) >= 2, \
        f"Expected at least 2 file_exists() checks in {file_path}, found {len(file_exists_matches)}. " \
        "The file should validate file existence before including."
