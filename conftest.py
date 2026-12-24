"""pytest-xdist 로 통합 테스트를 나눠 돌릴 때(`-n <수> --dist loadgroup`) 같은 서비스는 한 워커에 묶는다.

호출 간격·토큰 캐시·WebSocket 세션은 서비스 단위 제약이라 두 워커가 같은 서비스를 동시에 부르면 안 된다.
단위 테스트에는 묶음을 붙이지 않는다. `-n` 없이 돌리면 아무 영향이 없다.
"""

import pytest

_SERVICES = ("kis", "kiwoom", "nhplug", "dart", "ecos", "sec")


def _service(item: pytest.Item) -> str:
    """서비스 폴더(`kis/`)나 파일 이름의 단어(`test_kis_…`)로 정하고, 없으면 파일마다 따로 묶는다."""
    path = item.path.relative_to(item.config.rootpath)  # 체크아웃 폴더 이름(worktree 등)은 보지 않는다
    words = {*path.parent.parts, *path.stem.split("_")}
    if "cluefin-sec-notes" in path.parts:
        return "sec"
    return next((name for name in _SERVICES if name in words), item.path.stem)


@pytest.hookimpl(tryfirst=True)
def pytest_collection_modifyitems(items: list[pytest.Item]) -> None:
    for item in items:
        if item.get_closest_marker("integration"):
            item.add_marker(pytest.mark.xdist_group(_service(item)))
