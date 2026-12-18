"""Build the static comparison UI from the same sources as the FastAPI app."""
from pathlib import Path
import shutil

root = Path(__file__).resolve().parents[1]
site = root / 'docs'
for file in ['cases.json','report.json']:
    shutil.copyfile(root/'data'/file, site/file)
for source in (root/'web').glob('*.*'):
    text = source.read_text(encoding='utf8')
    if source.name == 'ui.js':
        text = text[:text.index('export async function api')] + "export {api} from './browser.js'\n" + text[text.index('export const status'):]
    if source.name == 'index.html':
        text = text.replace('/assets/', './').replace('● &nbsp; LOCAL DEMO','<a href="https://github.com/NitishChoubey/MatchLab">Source on GitHub</a>')
        text = text.replace('<details><summary>AI preference assistant','<details hidden><summary>AI preference assistant')
        text = text.replace('Last 10 snapshots on this computer','Last 10 snapshots in this browser')
        text = text.replace('<h2>Candidate profile</h2>', '<h2>Candidate profile</h2><p class="note">Search runs on your device. Custom text downloads MiniLM once. Example profiles use precomputed similarities.</p>')
    if source.name == 'main.js':
        text = text.replace('First use loads MiniLM on this computer.', 'Custom text may take a moment to load MiniLM.')
    (site/source.name).write_text(text,encoding='utf8')
(site/'.nojekyll').touch()
