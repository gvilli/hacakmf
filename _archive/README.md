# `_archive/` — stillgelegte Artefakte aus vorigen Hackathon-Durchläufen

Dieser Ordner sammelt Material, das von einer neueren Version **ersetzt** wurde, aber zu Referenzzwecken erhalten bleibt. Produktive Arbeit findet ausschließlich in den aktiven Ordnern (`training/`, `.agency/`, `backend/`, `frontend/`) statt — die Dateien hier sind **read-only Archiv**.

Aktueller Stand aktiver Materialien: **v1.2** (erste Iteration seit dem ersten Hackathon, 20.04.2026).

## `v1_hackathon/` — Originalmaterial des ersten Durchlaufs (Rev. 1.1, 18.03.2026)

Alles, was beim ersten Hackathon eingesetzt wurde und jetzt durch v1.2-Dokumente abgelöst ist.

| Archiv-Pfad | Ersetzt durch | Grund der Archivierung |
|---|---|---|
| `training/participant/playbook.md` | `training/participant/playbook_v2.md` | v1-Teilnehmer-Playbook; in v1.2 inhaltlich überarbeitet (SDD/TDD-Fokus, Trainer-Regie in separates Dokument ausgelagert). |
| `training/participant/playbook.pdf` | `training/participant/Teilnehmer_Playbook_v1.2.pdf` | PDF-Export des v1-Playbooks. |
| `training/participant/business-style.css` | — | CSS für HTML-Rendering des v1-Playbooks. v1.2 rendert direkt via pandoc + xelatex, keine CSS-Pipeline mehr nötig. |
| `training/trainer/trainer_guide.md` | `training/trainer/trainer_playbook_v2.md` | v1-Trainer-Guide; in v1.2 als eigenständiges Trainer-Playbook neu strukturiert (Regie, Interventionen, Stichproben). |
| `training/trainer/trainer_guide.pdf` | `training/trainer/Trainer_Playbook_v1.2.pdf` | PDF-Export des v1-Trainer-Guides. |
| `training/presentation.md` | `training/slides/Phase_Intros_v1.2.pptx` | v1-Marp-Slides; v1.2 nutzt ein pptxgenjs-generiertes Deck mit WHY-Intros je Phase. |
| `training/presentation.pdf` | `training/slides/Phase_Intros_v1.2.pdf` | PDF-Export der v1-Slides. |
| `training/presentation.pptx` | `training/slides/Phase_Intros_v1.2.pptx` | PowerPoint-Export der v1-Slides. |
| `training/agent_context_workshop.md` | — | KI-Kontextdatei, die ausschließlich die v1-Dateistruktur (`playbook.md`, `trainer_guide.md`, `presentation.md`) referenziert. Eine neue Agent-Kontext-Datei für v1.2 wird bei Bedarf frisch aufgesetzt. |

## Was **nicht** archiviert wurde

- `training/welcome_email.md` — weiterhin aktuell (verweist auf `setup_requirements.pdf`).
- `training/participant/setup_requirements.md/.pdf` — unverändert relevant; keine v1.2-Neufassung nötig.
- `.agency/workflows/_archive/deployment.md` — bereits zuvor intern archiviert, bleibt dort.
- Alle `.agency/`-Rollen, -Regeln, -Workflows, -Specs — aktive Konfiguration.
- Caches (`.pytest_cache`, `.ruff_cache`, `.venv`, `.next`, `coverage/`, `node_modules/`) — werden beim nächsten Build neu erzeugt und sind nicht Teil der "veralteten Daten".

## Rückholung aus dem Archiv

Falls Inhalte aus v1 in ein v1.2-Dokument zurückgeholt werden sollen, bitte den Inhalt **kopieren** (nicht verschieben) und im neuen Dokument als Quelle vermerken. Die Archiv-Dateien selbst bleiben unangetastet.
