# Corrected Python Examples: Experiential Learning Activities E3-E7

This folder contains corrected, runnable versions of the code excerpts supplied in `ppt_python_code.zip`.
The supplied archive described excerpts from **Student Performance Insight & Analytics System**. It was not the
Hostel Mess Nutrition & Budget Optimizer source code. The original slides omitted sections (shown as `...`) and
referenced shared project settings/functions that were not included. Those gaps have been completed here so the
examples can be run and tested independently.

## Files

- `analyzer.py` — student marks, percentage, grade and weak-subject analysis.
- `project_config.py` — shared subjects and thresholds.
- `exp3_module_review.py` — validated interactive report-card input (E3).
- `exp4_strings.py` — name cleaning, username creation, roll validation and searching (E4).
- `exp5_loop_control.py` — `break`, `continue` and `pass` examples (E5).
- `exp6_membership_enumerate_zip.py` — membership, `enumerate()` and `zip()` examples (E6).
- `exp7_collections.py` — integrated lists, dictionaries, sets, loops and functions (E7).
- `main.py` — demonstration that connects the modules.
- `test_all.py` — automated tests.

## Requirements

Python 3.9 or newer. No third-party packages are required.

## Run

```bash
python main.py
```

Run the interactive E3 report-card example separately:

```bash
python exp3_module_review.py
```

Run tests:

```bash
python -m unittest -v
```

## Notes

- Empty marks now return 0% instead of causing division by zero.
- Marks and attendance are validated.
- Empty searches return no matches.
- Average calculation returns `None` when no student has a present mark for that subject.
- `find_student()` returns the matching record or `None` if no match exists.
- `zip()` intentionally stops at the shortest input, as taught in E6.
- `pass` remains only as the deliberate placeholder example in E5.
