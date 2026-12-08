"""Public challenge topics. Registration is 'preparing': no submission, no cohort schedule, no personal data."""
import html
from graphics import CAPTIONS
e=lambda value:html.escape(str(value),quote=True)
PREPARING='신청 준비 중'
def build_challenges(data,page,head,foot,to,write):
    topics=data['topics']
    def notice():return '<p class="notice" data-registration="preparing">챌린지 신청은 준비 중입니다. 일정과 정원이 정해지면 이 페이지에서 알려 드릴게요. 지금은 신청을 받거나 개인정보를 입력받지 않습니다.</p>'
    def art(topic,path):
        name=topic.get('art','generic.svg')
        return f'''<img class="challenge-art" src="{to('assets/'+name,path)}" width="960" height="600" alt="{e(CAPTIONS.get(name,topic['description']))}">'''
    def card(topic,path,level='h3'):
        return f'''<article class="cohort state-upcoming" data-topic="{topic['id']}"><a class="art-link" href="{to('challenges/topics/'+topic['id']+'/',path)}" aria-label="{e(topic['title'])} 자세히 읽기">{art(topic,path)}</a><div class="cohort-info"><p class="state-label" data-registration="preparing">{PREPARING}</p><{level}>{e(topic['title'])}</{level}><p class="goal">{e(topic['description'])}</p><p>일정·정원은 정해지면 알려 드립니다.</p><a class="button primary" href="{to('challenges/topics/'+topic['id']+'/',path)}">주제 자세히 읽기 <span>↗</span></a></div></article>'''
    def art_actions(topic,path):
        name=topic.get('art','generic.svg');caption=CAPTIONS.get(name,topic['description'])
        return f'''<details class="image-actions"><summary>결과물 그림 전체보기·받기·설명 복사</summary><div class="action-row"><a data-challenge-image href="{to('images/'+name.removesuffix('.svg')+'/',path)}">전체보기·확대 ↗</a><a download href="{to('assets/'+name,path)}">이미지 받기 ↓</a></div><section data-copy-scope><p data-copy-text>{e(caption)}</p><button class="copy" data-copy="caption">짧은 설명 복사</button><p class="copy-status" data-copy-status role="status"></p></section></details>'''
    path='challenges/index.html'
    body=head(path,'챌린지')+'<main id="main"><section class="challenge-hero"><div class="wrap"><p class="eyebrow">챌린지 · '+PREPARING+'</p><h1>작은 결과물을<br>직접 만들어 보기.</h1><p>무엇을 만들지 먼저 보고,<br>관심 있는 주제를 골라 두세요.</p><a class="button primary" href="#topics">챌린지 주제 보기 ↓</a><p class="challenge-disclaimer">신청은 준비 중입니다.<br>일정과 정원이 정해지면 알려 드릴게요.</p></div></section><div class="wrap">'
    body+='<section class="challenge-group" id="topics"><h2>챌린지 주제</h2><div class="cohorts">'+''.join(card(t,path) for t in topics)+'</div></section>'+notice()+'</div></main>'+foot(path)
    write(path,page('태픽 챌린지',body,path,page_type='challenge'))
    for topic in topics:
        topic_path='challenges/topics/'+topic['id']+'/index.html'
        topic_body=head(topic_path,'챌린지')+f'''<main class="reading challenge-reading" id="main"><p class="state-label" data-registration="preparing">{PREPARING}</p><h1>{e(topic['title'])}</h1><p class="goal">{e(topic['description'])}</p>{art(topic,topic_path)}{art_actions(topic,topic_path)}{notice()}<p><a class="read" href="{to('challenges/',topic_path)}">← 전체 챌린지 보기</a></p></main>'''+foot(topic_path)
        write(topic_path,page(topic['title'],topic_body,topic_path,page_type='challenge'))
