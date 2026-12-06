# tapick.mag / 태픽

AI 뉴스·툴 매거진 태픽의 정적 사이트 소스입니다. 채택된 검정·웜화이트·라임 로고를 사용하며 무료 학습 자료와 바이브 코딩 챌린지는 준비 중으로 표시합니다.

`web/`의 콘텐츠·스타일·스크립트와 `brand/`의 채택 원본으로 `docs/`를 빌드합니다.

```sh
python3 scripts/build-site.py
python3 -m http.server 63122 --bind 127.0.0.1 --directory docs
```

의존성은 Python 3 표준 라이브러리뿐입니다. 공개 출력은 `docs/`이며 GitHub Pages 배포 소스는 main `/docs`를 사용합니다. 배포 대상 주소는 `https://tapick-mag.github.io/`입니다. 계정 전환과 배포 설정 변경 전에는 기존 주소와 사이트가 유지됩니다.

자료별 `/resources/<id>/`, 자료 수령 `/receive/?resource=<id>&version=<version>`, 챌린지 목록 `/challenges/`와 기수별 상세 경로를 사용합니다. `web/content.json`에서 공개 상태와 실제 파일을 관리합니다. 공개 자료는 누구나 열 수 있으며 사이트에 DM 발송·팔로우 확인·이메일 수집·방문 추적 기능은 없습니다.

기존 독립 서비스 `/answer/`는 원본 그대로 출력에 보존합니다. 별도 skills 저장소는 이 빌드에서 수정하지 않습니다. 글꼴은 기존 서비스의 Pretendard Variable과 해당 라이선스를 재사용합니다.
