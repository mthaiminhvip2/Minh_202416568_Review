# Local review experiment. Only this worktree is writable.
from pathlib import Path
import subprocess
p=Path('fix08/frontend/js/components/header.js')
def git(*args):return subprocess.check_output(['git','-C','fix08',*args],encoding='utf8').strip()
assert git('branch','--show-current')=='review/202416568-notifications'
assert git('rev-parse','HEAD')=='2f6260ba6b6f9f1749ac702234a8c35f2227d2f0'
assert not git('status','--porcelain')
s=p.read_text('utf8')
def change(old,new):
 global s
 assert s.count(old)==1,old
 s=s.replace(old,new)
change("  const loadDropdownList = async () => {", """  let page = 1;
  let isRead = null;
  let sequence = 0;
  const loadDropdownList = async () => {
    const requestId = ++sequence;
    dropdown.scrollTop = 0;""")
change("""    readAllBtn.addEventListener('click', async (e) => {
      e.stopPropagation();
      await markAllNotificationsRead();
      updateBadge(0);
      await loadDropdownList();
    });
    headerRow.append(readAllBtn);
    dropdown.append(headerRow);""","""    const errorBox = el('div', { role: 'alert', style: 'color:#b91c1c;font-size:13px;' });
    const filter = el('select', { 'aria-label': 'Trạng thái đọc' });
    for (const [value, label] of [['', 'Tất cả'], ['false', 'Chưa đọc'], ['true', 'Đã đọc']]) {
      filter.append(el('option', { value }, label));
    }
    filter.value = isRead === null ? '' : String(isRead);
    filter.addEventListener('change', () => {
      isRead = filter.value === '' ? null : filter.value === 'true';
      page = 1;
      loadDropdownList();
    });
    headerRow.append(readAllBtn);
    const controls = el('div', { style: 'padding:8px 14px;display:flex;justify-content:space-between;align-items:center;' });
    controls.append(filter);
    dropdown.append(headerRow, controls, errorBox);

    let saving = false;
    const save = async (action, onSuccess) => {
      if (saving || requestId !== sequence) return;
      saving = true;
      errorBox.textContent = '';
      try {
        await action();
        if (requestId === sequence) await onSuccess();
      } catch {
        if (requestId !== sequence) return;
        errorBox.textContent = 'Chưa thể đánh dấu đã đọc. Hãy thử lại.';
        errorBox.scrollIntoView({ block: 'nearest' });
      } finally {
        saving = false;
      }
    };
    readAllBtn.addEventListener('click', () => save(markAllNotificationsRead, () => {
      page = 1;
      return loadDropdownList();
    }));""")
change("""      const res = await fetchNotifications({ page: 1, limit: 12 });""","""      const res = await fetchNotifications({ page, limit: 12, isRead });
      if (requestId !== sequence) return;
      const last = Math.max(1, res.pagination.totalPages);
      if (page > last) {
        page = last;
        return loadDropdownList();
      }
      const pageButton = (label, target) => {
        const button = el('button', { type: 'button' }, label);
        button.disabled = target < 1 || target > last;
        button.addEventListener('click', () => {
          page = target;
          loadDropdownList();
        });
        return button;
      };
      controls.append(pageButton('Trước', page - 1), el('span', {}, page + '/' + last), pageButton('Sau', page + 1));""")
change("""        row.addEventListener('click', async () => {
          if (!item.isRead) {
            await markNotificationRead(item.id).catch(() => {});
          }
          const url = getTargetUrl(item);
          if (url) {
            window.location.href = url;
          } else {
            await loadDropdownList();
          }
        });""","""        const openTarget = () => {
          const url = getTargetUrl(item);
          if (url) window.location.href = url;
          else return loadDropdownList();
        };
        row.addEventListener('click', () => {
          if (item.isRead) return openTarget();
          return save(() => markNotificationRead(item.id), openTarget);
        });""")
change("""    } catch (err) {
      dropdown.append""","""    } catch (err) {
      if (requestId !== sequence) return;
      dropdown.append""")
change("    if (!isOpen) await loadDropdownList();","""    if (!isOpen) {
      page = 1;
      isRead = null;
      await loadDropdownList();
    } else {
      sequence++;
    }""")
change("    if (!wrapper.contains(e.target)) dropdown.style.display = 'none';","""    if (!e.composedPath().includes(wrapper) && dropdown.style.display === 'block') {
      sequence++;
      dropdown.style.display = 'none';
    }""")
p.write_text(s,encoding='utf8',newline='\n')
print(git('diff','--stat'))