import importlib.util
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = Path(os.environ.get('HV_SCRIPT', ROOT / 'hv-analysis/scripts/md_to_pdf.py'))

REPORT = """# Cursor 橫縱分析報告
> 研究時間：2026-11-18 | 所屬領域：AI 程式設計 | 研究對象類型：產品

## 一、一句話定義

正文裡提到所屬領域這四個字的句子要留著。
"""


class HvReportTests(unittest.TestCase):
    def convert(self, markdown_text):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / 'report.md'
            output = Path(tmp) / 'report.html'
            source.write_text(markdown_text, encoding='utf-8')
            subprocess.run([sys.executable, str(SCRIPT), str(source), str(output)], check=True, capture_output=True)
            return output.read_text(encoding='utf-8')

    def test_cover_meta_is_not_repeated_in_body(self):
        page = self.convert(REPORT)
        self.assertEqual(page.count('研究時間：2026-11-18'), 1)
        self.assertIn("<div class='meta'>研究時間：2026-11-18", page)
        self.assertNotIn('<blockquote>', page)
        self.assertEqual(page.count('Cursor 橫縱分析報告</h1>'), 1)
        self.assertIn('正文裡提到所屬領域這四個字的句子要留著。', page)
        self.assertIn('<html lang="zh-Hant-TW">', page)
        self.assertIn('PingFang TC', page)

    def test_body_sentence_is_kept_when_it_serves_as_meta(self):
        page = self.convert('# 標題\n\n所屬領域是 AI 程式設計，這句是正文。\n')
        self.assertEqual(page.count('所屬領域是 AI 程式設計，這句是正文。'), 2)

    def test_split_meta_without_meta_line(self):
        spec = importlib.util.spec_from_file_location('md_to_pdf', SCRIPT)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        self.assertEqual(module.split_meta('# 標題\n\n正文'), ('# 標題\n\n正文', ''))


if __name__ == '__main__':
    unittest.main()
