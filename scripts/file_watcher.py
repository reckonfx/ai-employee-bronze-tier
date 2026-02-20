import time
import logging
from pathlib import Path
from watchdog.observers.polling import PollingObserver as Observer
from watchdog.events import FileSystemEventHandler
from datetime import datetime

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('logs/file_watcher.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger('FileWatcher')

class DropFolderHandler(FileSystemEventHandler):
    def __init__(self, vault_path: str):
        self.vault_path = Path(vault_path)
        self.needs_action = self.vault_path / 'Needs_Action'
        self.needs_action.mkdir(exist_ok=True)

    def _process_file(self, path: Path):
        """Shared logic for handling a new file arrival."""
        if path.name.startswith('.') or '.tmp.' in path.name:
            return
        logger.info(f'New file detected: {path.name}')

        # Create metadata file
        timestamp = datetime.now().isoformat()
        meta_content = f"""---
type: file_drop
original_name: {path.name}
size: {path.stat().st_size} bytes
detected: {timestamp}
status: pending
priority: medium
---

## File Information
A new file has been dropped and needs processing.

## File Details
- **Name**: {path.name}
- **Size**: {path.stat().st_size} bytes
- **Time**: {timestamp}

## Suggested Actions
- [ ] Review file contents
- [ ] Categorize file type
- [ ] Process according to type
- [ ] Move to Done when complete
"""
        meta_path = self.needs_action / f'FILE_{path.stem}_{datetime.now().strftime("%Y%m%d_%H%M%S")}.md'
        meta_path.write_text(meta_content)
        logger.info(f'Created metadata: {meta_path.name}')

    def on_created(self, event):
        if event.is_directory:
            return
        self._process_file(Path(event.src_path))

    def on_moved(self, event):
        if event.is_directory:
            return
        # Fires when a .tmp file is renamed to its final name (e.g. by write tools)
        self._process_file(Path(event.dest_path))

def main():
    # Get script directory
    script_dir = Path(__file__).parent
    project_dir = script_dir.parent

    # Paths
    vault_path = project_dir / 'vault'
    inbox = vault_path / 'Inbox'

    # Create Inbox if doesn't exist
    inbox.mkdir(exist_ok=True)

    logger.info(f'Starting File System Watcher')
    logger.info(f'Monitoring: {inbox}')
    logger.info(f'Vault: {vault_path}')

    # Setup watcher
    event_handler = DropFolderHandler(str(vault_path))
    observer = Observer()
    observer.schedule(event_handler, str(inbox), recursive=False)
    observer.start()

    logger.info('Watcher is running. Press Ctrl+C to stop.')

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
        logger.info('Stopping watcher...')

    observer.join()

if __name__ == '__main__':
    main()
