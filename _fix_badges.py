import re
p = '/workspace/slim25/sungyeon/index.html'
s = open(p, encoding='utf-8').read()
print('before badge count:', s.count('<i class="ls-num">'))
s2 = re.sub(r'\n\s*<i class="ls-num">\d</i>', '', s)
s2 = re.sub(
    r'\.ls-num\{display:inline-grid.*?\.loc-shot>\.ls-num\{[^}]*\}\n', '', s2, flags=re.S)
s2 = s2.replace(
    '💡 휴대폰 <b>설정 → 위치(위치 서비스)</b>가 꺼져 있으면 이 버튼으로는 어떻게 해도 안 돼요. 함께 켜 주세요.',
    '💡 휴대폰 <b>설정 → 위치(위치 서비스)</b>가 꺼져 있으면 브라우저에서 허용해도 안 돼요. 함께 켜 주세요.')
open(p, 'w', encoding='utf-8').write(s2)
print('after badge count:', s2.count('ls-num'), '| tip:', '브라우저에서 허용해도' in s2, '| bytes', len(s2))
