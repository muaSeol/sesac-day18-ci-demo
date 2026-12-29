# 18일차 CI 시연: 온라인 서점의 배송비

PR 을 올리면 GitHub Actions 가 코드를 검사하고, 검사를 통과한 PR 만 main 에 병합되는 것을 수업에서 함께 보는 저장소입니다.

| 파일 | 하는 일 |
|---|---|
| `shipping.py` | 배송비 계산. 주문 금액이 5만 원 이상이면 0원, 아니면 3,000원입니다 |
| `test_shipping.py` | 49,999원, 50,000원, 50,001원의 배송비가 맞는지 확인하는 테스트 |
| `.github/workflows/ci.yml` | PR 과 main 에서 ruff, mypy, pytest 를 실행하는 워크플로 |

내 컴퓨터에서는 아래 명령으로 CI 와 같은 검사를 실행합니다.

```bash
uv run ruff check
uv run ruff format --check
uv run mypy shipping.py
uv run pytest
```
