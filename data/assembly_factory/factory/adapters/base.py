"""어댑터 계약 (002 4-5절). 모든 어댑터가 같은 네 가지를 구현한다.
금지: 프로파일 값 하드코딩, 원본 소스 덮어쓰기, out_dir 밖에 쓰기, 네트워크."""
from dataclasses import dataclass, field


@dataclass
class Artifact:
    files: list = field(default_factory=list)      # 만든 파일 경로
    measured: dict = field(default_factory=dict)   # 측정 원시값
    openable: dict = field(default_factory=dict)   # 다시 열어 본 결과(한 것/안 한 것)
    notes: list = field(default_factory=list)      # 사람이 봐야 할 것
    text: str = ""                                 # 산출물에서 다시 뽑은 글


class Adapter:
    name = ""

    def preflight(self, spec, profile):
        """폰트·템플릿·키트가 있는지. 문제 목록(빈 목록이면 통과)."""
        return []

    def build(self, spec, profile, src_dir, out_dir):
        raise NotImplementedError

    def measure(self, artifact, spec, profile, rules):
        """{규칙 id: (ok, 측정값, 찾은 것)} — 이 어댑터가 잴 수 있는 규칙만."""
        return {}

    def open_check(self, artifact):
        return artifact.openable
