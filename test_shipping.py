"""배송비 계산을 확인하는 테스트입니다."""

import pytest

from shipping import payment_total, shipping_fee


@pytest.mark.parametrize(("order_total", "fee"), [(49999, 3000), (50000, 0), (50001, 0)])
def test_shipping_fee(order_total: int, fee: int) -> None:
    """주문 금액이 5만 원 이상이면 배송비가 0원입니다."""
    assert shipping_fee(order_total) == fee


def test_payment_total() -> None:
    """24,000원과 20,000원짜리 책을 사면 배송비를 더해 47,000원을 냅니다."""
    assert payment_total([24000, 20000]) == 47000
