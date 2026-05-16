"""
code_analyzer.py — Phân tích code tìm "tội danh" để roast
"""
import re
from dataclasses import dataclass, field


@dataclass
class CodeProfile:
    """Hồ sơ tội trạng của một đoạn code"""
    language: str = "unknown"
    total_lines: int = 0
    longest_function_lines: int = 0
    var_count: int = 0
    console_log_count: int = 0
    todo_count: int = 0
    commented_code_lines: int = 0
    empty_catch_count: int = 0
    nested_callback_depth: int = 0
    magic_numbers: list = field(default_factory=list)
    bad_names: list = field(default_factory=list)
    duplicate_blocks: int = 0
    any_type_count: int = 0
    has_no_error_handling: bool = False
    total_functions: int = 0
    patterns: list = field(default_factory=list)


def analyze_code(code: str) -> CodeProfile:
    """Phân tích code và trả về hồ sơ"""
    profile = CodeProfile()
    lines = code.split('\n')
    profile.total_lines = len(lines)

    if profile.total_lines == 0:
        profile.patterns.append("empty_code")
        return profile

    # Detect language
    profile.language = detect_language(code)

    # Find bad variable names (single letter, temp, data, foo, bar)
    bad_name_pattern = r'\b(var|let|const)\s+(x|y|z|temp|data|foo|bar|baz|tmp|val|obj|arr|fn|stuff|thing|result)\b'
    bad_matches = re.findall(bad_name_pattern, code, re.IGNORECASE)
    profile.bad_names = [m[1] for m in bad_matches]
    if bad_matches:
        profile.patterns.append("bad_variable_names")

    # Count var usage
    profile.var_count = len(re.findall(r'\bvar\s+', code))

    # ES6+ check: using var in modern JS is a sin
    if profile.var_count > 0 and profile.language in ("javascript", "typescript"):
        profile.patterns.append("var_usage_js")
        profile.var_count += len(re.findall(r'\bvar\s+', code))

    # Count console.log
    profile.console_log_count = len(re.findall(r'console\.log', code))
    if profile.console_log_count > 0:
        profile.patterns.append("console_log_abuse")
    if profile.console_log_count > 5:
        profile.patterns.append("console_log_massacre")

    # Count TODO/FIXME/HACK
    profile.todo_count = len(re.findall(r'//\s*(TODO|FIXME|HACK|XXX)', code, re.IGNORECASE))
    profile.todo_count += len(re.findall(r'#\s*(TODO|FIXME|HACK|XXX)', code, re.IGNORECASE))
    if profile.todo_count > 0:
        profile.patterns.append("todo_graveyard")

    # Find empty catch blocks
    empty_catch = re.findall(r'catch\s*\([^)]*\)\s*\{\s*\}', code)
    profile.empty_catch_count = len(empty_catch)
    if profile.empty_catch_count > 0:
        profile.patterns.append("empty_catch_yolo")

    # Count commented-out code (lines starting with // or # that look like code)
    commented_code = 0
    for line in lines:
        stripped = line.strip()
        if re.match(r'^(//|#)\s*(var |let |const |function |if |for |while |return |import |export |class |def |print )', stripped):
            commented_code += 1
    profile.commented_code_lines = commented_code
    if commented_code > 0:
        profile.patterns.append("zombie_code")

    # Find magic numbers (excluding common ones like 0, 1, -1, 100, etc.)
    magic_pattern = r'(?<![a-zA-Z0-9_])(?!0\b|1\b|-1\b|2\b|10\b|100\b|200\b|404\b|500\b|200\b)\d{3,}(?![a-zA-Z0-9_])'
    magic_matches = re.findall(magic_pattern, code)
    # Also find suspicious small numbers used in comparisons
    suspicious_small = re.findall(r'[=!<>]+\s*(42|69|666|777|1337|9000|9001)\b', code)
    profile.magic_numbers = magic_matches + suspicious_small
    if profile.magic_numbers:
        profile.patterns.append("magic_numbers")

    # Any type in TypeScript
    profile.any_type_count = len(re.findall(r':\s*any\b', code))
    if profile.any_type_count > 0:
        profile.patterns.append("any_type_abuse")

    # Find functions and their lengths
    functions = find_functions(code)
    profile.total_functions = len(functions)
    if functions:
        profile.longest_function_lines = max(f[2] for f in functions)
        long_funcs = [f for f in functions if f[2] > 50]
        if long_funcs:
            profile.patterns.append("long_function")
        if any(f[2] > 100 for f in functions):
            profile.patterns.append("function_novel")

    # Nested callback depth (simple check for )} or }))
    depth = 0
    max_depth = 0
    for ch in code:
        if ch == '{':
            depth += 1
            max_depth = max(max_depth, depth)
        elif ch == '}':
            depth -= 1
    profile.nested_callback_depth = max_depth
    if max_depth > 4:
        profile.patterns.append("callback_hell")

    # Check for no error handling in functions that do I/O
    has_http_calls = bool(re.search(r'fetch\(|axios\.|http\.|requests\.|urllib', code))
    has_try_catch = 'try' in code or 'except' in code or '.catch(' in code
    if has_http_calls and not has_try_catch:
        profile.has_no_error_handling = True
        profile.patterns.append("no_error_handling_yolo")

    # Detect duplicate code blocks (simple: repeated 3+ line sequences)
    profile.duplicate_blocks = detect_duplicates(lines)

    # If no patterns found but code exists
    if not profile.patterns and profile.total_lines > 0:
        profile.patterns.append("too_good")

    return profile


def detect_language(code: str) -> str:
    """Guess programming language from code content"""
    if 'func ' in code or 'package main' in code:
        return 'go'
    if 'fn ' in code and '->' in code:
        return 'rust'
    if 'def ' in code and 'import ' not in code[:50]:
        return 'python'
    if 'import React' in code or 'export default' in code or 'const ' in code:
        if ': ' in code and 'interface ' in code:
            return 'typescript'
        return 'javascript'
    if '<?php' in code:
        return 'php'
    if 'class ' in code and 'public ' in code:
        return 'java'
    if '#include' in code:
        return 'cpp'
    if '<html' in code.lower() or '<div' in code.lower():
        return 'html'
    return 'unknown'


def find_functions(code: str) -> list:
    """Find functions and return [(name, start_line, length), ...]"""
    lines = code.split('\n')
    functions = []
    current_func = None
    brace_depth = 0
    
    func_patterns = [
        r'(?:function\s+(\w+)|(\w+)\s*=\s*(?:async\s+)?\(|def\s+(\w+)|(\w+)\s*:\s*\([^)]*\)\s*=>)',
    ]
    
    for i, line in enumerate(lines):
        for pattern in func_patterns:
            match = re.search(pattern, line)
            if match:
                name = match.group(1) or match.group(2) or match.group(3) or match.group(4)
                if name and current_func is None:
                    current_func = (name or 'anonymous', i)
                    brace_depth = 0
        
        brace_depth += line.count('{') - line.count('}')
        # Python: track indentation changes
        if current_func and brace_depth == 0 and i > current_func[1] + 1:
            length = i - current_func[1] + 1
            if length >= 2:
                functions.append((current_func[0], current_func[1], length))
            current_func = None
    
    if current_func:
        length = len(lines) - current_func[1]
        functions.append((current_func[0], current_func[1], length))
    
    return functions


def detect_duplicates(lines: list) -> int:
    """Detect duplicate 3+ line blocks (simplified)"""
    seen = {}
    duplicates = 0
    for i in range(len(lines) - 3):
        block = '\n'.join(lines[i:i+3]).strip()
        if len(block) > 20 and not block.startswith('//') and not block.startswith('#'):
            if block in seen:
                duplicates += 1
            seen[block] = i
    return duplicates
