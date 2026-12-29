"""배송비 계산을 확인하는 테스트입니다."""

import pytest

from shipping import shipping_fee


@pytest.mark.parametrize(("order_total", "fee"), [(49999, 3000), (50000, 0), (50001, 0)])
def test_shipping_fee(order_total: int, fee: int) -> None:
    """주문 금액이 5만 원 이상이면 배송비가 0원입니다."""
    assert shipping_fee(order_total) == fee
