"""텍스트→결과물 조립 공장 1호기 (TASK-20261120-002). LLM은 spec.json만, 조립·검사는 이 패키지가 한다."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent   # data/assembly_factory
DATA = ROOT.parent                              # data/
