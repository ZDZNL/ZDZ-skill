"""
中文文本格式约束引擎（Chinese Text Format Constraint Engine）
=============================================================
适用于所有文本生成场景的预检查与自动修复。
基于 CONSTRAINTS.md §9 中文格式铁律。
"""

import re

# ── 9.1 全角半角字符 ─────────────────────────────────────────────

def fix_chinese_quotes(text):
    """Replace half-width quotes "" with full-width curly quotes \u201c\u201d
    in Chinese text context. Preserves quotes inside URLs and English text."""
    
    lines = text.split('\n')
    result = []
    
    for line in lines:
        if not re.search(r'[\u4e00-\u9fff]', line):
            result.append(line)
            continue
        if line.strip().startswith('http') or line.strip().startswith('//'):
            result.append(line)
            continue
        
        chars = list(line)
        i = 0
        in_quote = False
        
        while i < len(chars):
            if chars[i] == '"':
                prev = chars[i-1] if i > 0 else ''
                next_c = chars[i+1] if i < len(chars)-1 else ''
                
                is_chinese_context = (
                    (prev and ord(prev) > 0x2000 and ord(prev) < 0x2FFFF) or
                    (next_c and ord(next_c) > 0x2000 and ord(next_c) < 0x2FFFF) or
                    prev in '）》。，；：？！、' or
                    next_c in '（《'
                )
                
                if is_chinese_context:
                    if not in_quote:
                        chars[i] = '\u201c'
                        in_quote = True
                    else:
                        chars[i] = '\u201d'
                        in_quote = False
            
            i += 1
        
        result.append(''.join(chars))
    
    return '\n'.join(result)


def fix_chinese_single_quotes(text):
    """Replace half-width single quotes ' in Chinese context."""
    if not re.search(r'[\u4e00-\u9fff]', text):
        return text
    lines = text.split('\n')
    result = []
    for line in lines:
        if not re.search(r'[\u4e00-\u9fff]', line):
            result.append(line)
            continue
        chars = list(line)
        i = 0
        in_quote = False
        while i < len(chars):
            if chars[i] == "'":
                prev = chars[i-1] if i > 0 else ''
                next_c = chars[i+1] if i < len(chars)-1 else ''
                is_cn = (prev and ord(prev) > 0x2000) or (next_c and ord(next_c) > 0x2000)
                if is_cn:
                    if not in_quote:
                        chars[i] = '\u2018'
                        in_quote = True
                    else:
                        chars[i] = '\u2019'
                        in_quote = False
            i += 1
        result.append(''.join(chars))
    return '\n'.join(result)


def verify_quotes(text):
    """Return count of half-width quotes in Chinese context.
    Used as pre-generation gate: >0 = FAIL."""
    issues = 0
    lines = text.split('\n')
    for i, line in enumerate(lines, 1):
        if not re.search(r'[\u4e00-\u9fff]', line):
            continue
        for m in re.finditer(r'[\u4e00-\u9fff]"', line):
            issues += 1
    return issues


# ── 9.2 学术关键词检查 ──────────────────────────────────────────

def check_keyword_overlap(keywords):
    """Check for semantic overlap between keywords.
    Returns list of (pair, reason) for overlapping pairs."""
    warnings = []
    kw = [k.strip() for k in keywords.split('；') if k.strip()]
    
    # Known overlapping pairs
    overlap_pairs = [
        ('域外管辖', '跨境司法', '域外管辖是法理基础，跨境司法是实践表现，二者语义重叠'),
    ]
    
    for a, b, reason in overlap_pairs:
        if a in kw and b in kw:
            warnings.append((f'{a} / {b}', reason))
    
    return warnings


def check_keyword_count(keywords):
    """Check keyword count (recommend ≤6)."""
    kw = [k.strip() for k in keywords.split('；') if k.strip()]
    if len(kw) > 6:
        return [f'关键词数量 {len(kw)}，建议不超过6个']
    return []


# ── 9.3 尾注编号检查 ──────────────────────────────────────────

SUP_MAP = {
    '¹': '1', '²': '2', '³': '3', '⁴': '4', '⁵': '5',
    '⁶': '6', '⁷': '7', '⁸': '8', '⁹': '9', '⁰': '0',
}

def check_footnote_sequence(text):
    """Check footnote markers are sequential 1,2,3... in body text.
    Returns list of issues. Empty list = PASS."""
    issues = []
    
    sup_pat = re.compile(r'[¹²³⁴⁵⁶⁷⁸⁹⁰]+')
    markers = sup_pat.findall(text.split('## 尾注')[0] if '## 尾注' in text else text)
    
    nums = []
    for m in markers:
        try:
            nums.append(int(''.join(SUP_MAP.get(c, c) for c in m)))
        except ValueError:
            pass
    
    if not nums:
        return ['正文中未找到尾注标记']
    
    expected = list(range(1, len(nums) + 1))
    if nums != expected:
        for i, (a, e) in enumerate(zip(nums, expected)):
            if a != e:
                issues.append(f'尾注编号错位：位置{i+1}处为{a}，应为{e}')
        issues.append(f'总计{len(nums)}个标记，范围{min(nums)}-{max(nums)}')
    
    return issues


# ── 9.6 禁止模式 ───────────────────────────────────────────────

FORBIDDEN_HEADINGS = [
    '痛点与对策指向',
    '风险矩阵',
    '综合风险矩阵',
]

def check_forbidden_patterns(text):
    """Check for forbidden policy-advice patterns in academic text."""
    warnings = []
    for pattern in FORBIDDEN_HEADINGS:
        if pattern in text:
            warnings.append(f'禁止模式：正文含资政化标题「{pattern}」')
    return warnings


# ── 全面预检查 ─────────────────────────────────────────────────

def preflight_check(text, context='unknown'):
    """Run ALL constraint checks. Returns (issues: list, is_clean: bool)."""
    all_issues = []
    
    # 9.1 引号
    halfwidth = verify_quotes(text)
    if halfwidth > 0:
        all_issues.append(f'[9.1] 中文语境发现{halfwidth}处半角引号')
    
    # 9.3 尾注连续性
    fn_issues = check_footnote_sequence(text)
    all_issues.extend(fn_issues)
    
    # 9.6 禁止模式
    forbidden = check_forbidden_patterns(text)
    all_issues.extend(forbidden)
    
    # 关键词检查（如果存在关键词行）
    for line in text.split('\n'):
        if line.strip().startswith('**关键词：**') or line.strip().startswith('关键词：'):
            kw = line.split('：', 1)[1] if '：' in line else line.split(':', 1)[1] if ':' in line else ''
            overlap = check_keyword_overlap(kw)
            for pair, reason in overlap:
                all_issues.append(f'[9.2] 关键词语义重叠：{pair} — {reason}')
            count_issues = check_keyword_count(kw)
            for issue in count_issues:
                all_issues.append(f'[9.2] {issue}')
    
    return all_issues, len(all_issues) == 0


# ── 入口 ───────────────────────────────────────────────────────

if __name__ == '__main__':
    import sys
    
    # Test mode
    test_text = '中国司法部确定"94家公证机构"开展试点。'
    assert verify_quotes(test_text) == 2, 'verify_quotes test failed'
    fixed = fix_chinese_quotes(test_text)
    assert verify_quotes(fixed) == 0, 'fix_chinese_quotes test failed'
    assert '\u201c' in fixed and '\u201d' in fixed
    
    # Keyword overlap test
    kw_test = '域外管辖；法国华人；跨境司法；数字支付；文物追索；对抗性叙事'
    overlap = check_keyword_overlap(kw_test)
    assert len(overlap) == 1, f'Expected 1 overlap, got {len(overlap)}'
    
    print('ALL CONSTRAINT ENGINE TESTS PASSED')
