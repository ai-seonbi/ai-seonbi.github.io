"""Original tapick SVG scenes. No third-party image or logo content."""
import html
def txt(x,y,text,size=44,fill='#171717',weight=700):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{weight}">{html.escape(text)}</text>'
def rect(x,y,w,h,fill='#F5F3EC',radius=18):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{fill}" stroke="#171717" stroke-width="3"/>'
def person(x,y):
    return f'<g transform="translate({x} {y})"><circle cx="0" cy="0" r="36" fill="#F5F3EC" stroke="#171717" stroke-width="4"/><path d="M-34 -9Q0 -65 35 -9" fill="#171717"/><circle cx="-12" cy="3" r="3"/><circle cx="12" cy="3" r="3"/><path d="M-9 18H9M-65 121Q-60 50 0 50Q60 50 65 121" fill="#D9FF43" stroke="#171717" stroke-width="4"/><path d="M-50 78L-100 126M50 78L100 126" fill="none" stroke="#171717" stroke-width="12" stroke-linecap="round"/></g>'
def scene(title,body,bg='#E6E5DB'):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="960" height="600" viewBox="0 0 960 600"><title>{html.escape(title)}</title><rect width="960" height="600" fill="{bg}"/><g font-family="Pretendard,Apple SD Gothic Neo,Noto Sans KR,sans-serif" fill="#171717">{body}</g></svg>'
def graphics():
    art={}
    art['skill.svg']=scene('같은 설명을 반복하다 SKILL.md에 작업 순서를 정리하는 장면',txt(48,78,'같은 설명, 또 쓰고 있나요?')+person(180,332)+rect(55,130,365,123)+txt(82,181,'이 순서로',44)+txt(82,226,'이번에도!',44)+rect(470,139,443,345,'#171717')+txt(502,205,'한 번 정리한 순서',44,'#D9FF43')+txt(502,278,'SKILL.md',55,'#F5F3EC')+'<path d="M508 323H860M508 369H823M508 415H851" stroke="#F5F3EC" stroke-width="9"/><path d="M320 385H446L421 361M446 385L421 409" fill="none" stroke="#171717" stroke-width="5"/>'+txt(48,556,'다시 쓰는 작업 순서',30))
    art['prompt.svg']=scene('회의가 끝난 뒤 메모에서 결정과 할 일을 나누는 장면',txt(48,78,'회의는 끝났는데, 할 일은?')+rect(48,129,365,348)+txt(76,190,'회의 메모',46)+'<path d="M79 235H372M79 277H334M79 319H363M79 361H302" stroke="#92988A" stroke-width="8"/>'+person(335,405)+rect(486,129,424,154,'#D9FF43')+txt(515,191,'결정',46)+txt(515,246,'정한 내용',44)+rect(486,314,424,163)+txt(515,377,'할 일',46)+txt(515,435,'담당 · 기한',44)+'<path d="M423 296H472L450 275M472 296L450 317" fill="none" stroke="#171717" stroke-width="5"/>'+txt(48,556,'메모는 그대로, 정리 기준은 분명하게',30),'#E9EDDC')
    art['news.svg']=scene('일부 모델의 지원 종료 예정일과 적용 범위를 확인하는 달력 장면',txt(48,78,'전부 종료? 일부 모델만.')+rect(48,132,391,348)+rect(48,132,391,80,'#D9FF43')+txt(84,187,'지원 변경 예정',44)+txt(87,332,'12.14',87)+txt(87,412,'2026',38)+rect(485,133,425,347,'#171717')+txt(517,205,'먼저 확인할 것',44,'#D9FF43')+txt(517,283,'대상 모델',43,'#F5F3EC')+txt(517,352,'구독 예외',43,'#F5F3EC')+txt(517,421,'원문과 날짜',43,'#F5F3EC')+txt(48,556,'GitHub 발표 원문으로 확인하기',30))
    art['tips.svg']=scene('답변 두 개를 나란히 두고 입력과 목표와 비교 기준을 고정하는 장면',txt(48,78,'답이 다르면, 조건부터.')+rect(48,134,412,260)+rect(500,134,412,260)+txt(80,195,'답변 A',46)+txt(532,195,'답변 B',46)+'<path d="M82 243H420M82 284H369M82 325H401M533 243H872M533 284H815M533 325H852" stroke="#92988A" stroke-width="8"/>'+rect(48,428,864,94,'#D9FF43')+txt(89,489,'같은 입력 · 목표 · 비교 기준',43))
    art['vibe-coding.svg']=scene('만들어 볼 할 일 화면을 그린 태픽 자체 그림',txt(48,78,'작게 만드는 내 할 일 화면')+rect(49,128,862,355,'#171717')+rect(75,155,810,302)+txt(104,214,'오늘 할 일',46)+rect(105,245,363,75,'#D9FF43')+txt(126,296,'작은 기능 하나',42)+rect(105,344,363,75)+txt(126,394,'직접 눌러 보기',42)+person(712,280)+txt(48,556,'챌린지 목표 · 직접 만들어 볼 화면',30),'#D9FF43')
    art['prompt-lab.svg']=scene('같은 메모를 두 요청문으로 정리해 보는 챌린지 결과물',txt(48,78,'같은 메모, 다른 요청문')+rect(49,132,405,350)+rect(504,132,405,350)+txt(78,197,'요청문 A',46)+txt(533,197,'요청문 B',46)+rect(78,229,347,75,'#D9FF43')+txt(98,281,'결정만 모으기',42)+rect(533,229,347,75,'#D9FF43')+txt(553,281,'할 일 나누기',42)+'<path d="M81 347H408M81 393H350M536 347H860M536 393H801" stroke="#92988A" stroke-width="8"/>'+txt(48,556,'챌린지 목표 · 두 요청문 비교하기',30),'#D9FF43')
    art['generic.svg']=scene('새 글의 그림은 준비 중입니다',txt(56,252,'이 글의 그림은',62)+txt(56,342,'아직 준비 중입니다.',62)+txt(56,514,'임시 표시 · 다른 글의 그림을 대신 쓰지 않습니다',30))
    return art

CAPTIONS={'skill.svg':'같은 작업 설명을 되풀이하는 대신 순서와 확인 기준을 한 파일에 정리합니다.','prompt.svg':'회의 메모에서 결정과 할 일을 나누고, 담당자와 기한이 없으면 확인이 필요하다고 적습니다.','news.svg':'일부 Copilot 모델의 지원 변경 예정일입니다. 대상 모델과 구독 예외는 원문에서 확인합니다.','tips.svg':'AI 답변을 비교하기 전에 입력과 목표, 비교 기준을 같게 둡니다.','vibe-coding.svg':'할 일을 적고 상태를 바꾸는 작은 화면을 만드는 챌린지 목표입니다.','prompt-lab.svg':'같은 메모를 서로 다른 요청문으로 정리해 비교하는 챌린지 목표입니다.'}
