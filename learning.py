import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime, timedelta

DATETIME_FORMAT = "%Y-%m-%d %H:%M:%S"

FONT_FAMILY = "Segoe UI"
FONT_SMALL = (FONT_FAMILY, 9)
FONT_NORMAL = (FONT_FAMILY, 10)
FONT_MEDIUM = (FONT_FAMILY, 11, "bold")
FONT_SUBTITLE = (FONT_FAMILY, 14, "bold")

SIDEBAR_BG = "#111827"
ACTIVE_BG = "#2563eb"
TEXT_LIGHT = "#ffffff"
TEXT_MUTED = "#6b7280"
MAIN_BG = "#f3f4f6"
CARD_BG = "#ffffff"
SKELETON = "#e5e7eb"
CARD_PADDING = 16
PAGE_PADDING = 20

PAGE_SIZE = 8
BORDER = "#e5e7eb"
SEARCH_PLACEHOLDER = "Search reservations..."
ALL_STATUSES = "All Statuses"
ALL_EQUIPMENT = "All Equipment"
STATUSES = ["Pending", "Approved", "Rejected", "Cancelled", "Completed"]

COLOR_PENDING = "#f59e0b"
COLOR_APPROVED = "#10b981"
COLOR_CANCELLED = "#6b7280"
COLOR_REJECTED = "#ef4444"
COLOR_COMPLETED = "#3b82f6"

INPUT_DATE = "%Y-%m-%d"
INPUT_TIME = "%H:%M"


def create_card(parent, padding=12, **kwargs):
    frame = tk.Frame(parent, bg=CARD_BG, padx=padding, pady=padding, **kwargs)
    return frame


def create_page_header(parent, title, subtitle):
    box = tk.Frame(parent, bg=MAIN_BG)
    tk.Label(box, text=title, bg=MAIN_BG, fg=SIDEBAR_BG, font=(FONT_FAMILY, 18, "bold"), anchor="w").pack(fill="x")
    tk.Label(box, text=subtitle, bg=MAIN_BG, fg=TEXT_MUTED, font=FONT_NORMAL, anchor="w").pack(fill="x")
    return box


def create_primary_button(parent, text, command):
    return tk.Button(parent, text=text, command=command, bg=ACTIVE_BG, fg=TEXT_LIGHT, relief="flat", padx=12, pady=6, font=FONT_NORMAL, cursor="hand2")


def create_secondary_button(parent, text, command):
    return tk.Button(parent, text=text, command=command, bg=CARD_BG, fg=SIDEBAR_BG, relief="flat", highlightthickness=1, highlightbackground=BORDER, padx=12, pady=6, font=FONT_NORMAL, cursor="hand2")


def create_danger_button(parent, text, command):
    return tk.Button(parent, text=text, command=command, bg=COLOR_REJECTED, fg=TEXT_LIGHT, relief="flat", padx=12, pady=6, font=FONT_NORMAL, cursor="hand2")


def create_search_bar(parent, placeholder, on_search):
    frame = create_card(parent, padding=8, highlightthickness=1, highlightbackground=BORDER)
    entry = tk.Entry(frame, relief="flat", font=FONT_NORMAL, fg=TEXT_MUTED)
    entry.insert(0, placeholder)
    entry.pack(fill="x", expand=True)

    def on_focus_in(_):
        if entry.get() == placeholder:
            entry.delete(0, "end")
            entry.configure(fg=SIDEBAR_BG)

    def on_focus_out(_):
        if not entry.get().strip():
            entry.insert(0, placeholder)
            entry.configure(fg=TEXT_MUTED)

    entry.bind("<FocusIn>", on_focus_in)
    entry.bind("<FocusOut>", on_focus_out)
    entry.bind("<Return>", lambda _: on_search("" if entry.get().strip() == placeholder else entry.get().strip()))
    return frame, entry


def create_combobox(parent, label, values, width=18):
    frame = tk.Frame(parent, bg=CARD_BG)
    tk.Label(frame, text=label, bg=CARD_BG, fg=TEXT_MUTED, font=FONT_SMALL).pack(anchor="w")
    combo = ttk.Combobox(frame, values=values, width=width, state="readonly", font=FONT_NORMAL)
    combo.pack(fill="x")
    return frame, combo


def create_text_input(parent, label, width=None):
    frame = tk.Frame(parent, bg=CARD_BG)
    tk.Label(frame, text=label, bg=CARD_BG, fg=TEXT_MUTED, font=FONT_SMALL).pack(anchor="w")
    entry = tk.Entry(frame, relief="solid", bd=1, font=FONT_NORMAL, width=width or 20)
    entry.pack(fill="x")
    return frame, entry


def create_data_table(parent, columns, headings, height=8):
    frame = tk.Frame(parent, bg=CARD_BG)
    tree = ttk.Treeview(frame, columns=columns, show="headings", height=height)
    for col, head in zip(columns, headings):
        tree.heading(col, text=head)
    scrollbar = ttk.Scrollbar(frame, orient="vertical", command=tree.yview)
    tree.configure(yscrollcommand=scrollbar.set)
    tree.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")
    return frame, tree


def populate_data_table(tree, rows):
    for item in tree.get_children():
        tree.delete(item)
    for row in rows:
        status = row[5] if len(row) > 5 else ""
        tree.insert("", "end", values=row, tags=(status,))


def create_status_badge(parent, status):
    colors = {
        "Pending": COLOR_PENDING,
        "Approved": COLOR_APPROVED,
        "Cancelled": COLOR_CANCELLED,
        "Rejected": COLOR_REJECTED,
        "Completed": COLOR_COMPLETED,
    }
    return tk.Label(parent, text=status, bg=colors.get(status, TEXT_MUTED), fg=TEXT_LIGHT, font=FONT_SMALL, padx=10, pady=3)


def apply_status_badges(tree, _column):
    tree.tag_configure("Pending", foreground=COLOR_PENDING)
    tree.tag_configure("Approved", foreground=COLOR_APPROVED)
    tree.tag_configure("Cancelled", foreground=COLOR_CANCELLED)
    tree.tag_configure("Rejected", foreground=COLOR_REJECTED)
    tree.tag_configure("Completed", foreground=COLOR_COMPLETED)


def _val(obj, key, default=None):
    if isinstance(obj, dict):
        return obj.get(key, default)
    return getattr(obj, key, default)


def format_datetime(value):
    try:
        dt = datetime.strptime(str(value), DATETIME_FORMAT)
    except (ValueError, TypeError):
        return str(value or "")
    return f"{dt.strftime('%b')} {dt.day}, {dt.year}  {dt.strftime('%I:%M %p')}"


class DummyUser:
    def __init__(self, user_id=1, admin=True):
        self.id = user_id
        self._admin = admin

    def is_admin(self):
        return self._admin


class DummyReservationService:
    def __init__(self):
        now = datetime.now().replace(minute=0, second=0, microsecond=0)
        self.equipment = [
            {"id": 1, "name": "Oscilloscope", "status": "Available"},
            {"id": 2, "name": "3D Printer", "status": "Available"},
        ]
        self.reservations = [
            {
                "id": 101,
                "user_id": 1,
                "equipment_id": 1,
                "start_time": now.strftime(DATETIME_FORMAT),
                "end_time": (now + timedelta(hours=2)).strftime(DATETIME_FORMAT),
                "status": "Pending",
                "purpose": "Lab test",
                "rejection_reason": "",
            }
        ]

    def get_all_reservations(self):
        return list(self.reservations)

    def get_user_reservations(self, user_id):
        return [r for r in self.reservations if r["user_id"] == user_id]

    def get_equipment_options(self):
        return list(self.equipment)

    def get_user_name(self, user_id):
        return f"User #{user_id}"

    def get_equipment_name(self, equipment_id):
        for item in self.equipment:
            if item["id"] == equipment_id:
                return item["name"]
        return f"Equipment #{equipment_id}"

    def approve(self, rid, _user_id):
        self._set_status(rid, "Approved")

    def reject(self, rid, _user_id, reason):
        self._set_status(rid, "Rejected", reason)

    def complete(self, rid, _user_id):
        self._set_status(rid, "Completed")

    def cancel(self, rid, _user_id):
        self._set_status(rid, "Cancelled")

    def _set_status(self, rid, status, reason=""):
        for r in self.reservations:
            if r["id"] == rid:
                r["status"] = status
                r["rejection_reason"] = reason

    def create_reservation(self, user_id, equipment_id, start_time, end_time, purpose):
        new_id = max((r["id"] for r in self.reservations), default=100) + 1
        self.reservations.append({
            "id": new_id,
            "user_id": user_id,
            "equipment_id": equipment_id,
            "start_time": start_time,
            "end_time": end_time,
            "status": "Pending",
            "purpose": purpose,
            "rejection_reason": "",
        })


class ReservationsView(tk.Frame):
    def __init__(self, parent, current_user, reservation_service, equipment_service=None):
        super().__init__(parent, bg=MAIN_BG)
        self.pack(fill="both", expand=True)

        self.current_user = current_user
        self.reservation_service = reservation_service
        self.equipment_service = equipment_service
        self.is_admin = current_user.is_admin()
        self.user_id = getattr(current_user, "id", None) or getattr(current_user, "user_id", None)

        self.rows = []
        self.filtered = []
        self.page_rows = []
        self.equipment_options = []
        self.current_page = 1
        self.search_text = ""
        self._user_names = {}

        self.body = tk.Frame(self, bg=MAIN_BG)
        self.body.pack(fill="both", expand=True, padx=PAGE_PADDING, pady=PAGE_PADDING)

        self._build_header()
        self._build_stats()
        self._build_toolbar()
        self._build_table_card()
        self.reload()

    def _build_header(self):
        header = tk.Frame(self.body, bg=MAIN_BG)
        header.pack(fill="x", pady=(0, 18))

        icon = tk.Canvas(header, width=52, height=52, bg=MAIN_BG, highlightthickness=0)
        icon.create_rectangle(0, 0, 52, 52, fill=ACTIVE_BG, outline="")
        icon.create_text(26, 26, text="▦", fill=TEXT_LIGHT, font=(FONT_FAMILY, 20, "bold"))
        icon.pack(side="left", padx=(0, 16))

        title = "Reservations Management" if self.is_admin else "My Reservations"
        subtitle = "View and manage equipment reservations." if self.is_admin else "Track and manage your equipment reservations."
        create_page_header(header, title, subtitle).pack(side="left", fill="x", expand=True)

    def _build_stats(self):
        container = tk.Frame(self.body, bg=MAIN_BG)
        container.pack(fill="x", pady=(0, 16))
        for col in range(4):
            container.columnconfigure(col, weight=1, uniform="stats")

        self.stat_total = self._stat_card(container, 0, "Total Reservations", ACTIVE_BG, "▦")
        self.stat_pending = self._stat_card(container, 1, "Pending", COLOR_PENDING, "◷")
        self.stat_approved = self._stat_card(container, 2, "Approved", COLOR_APPROVED, "✓")
        self.stat_cancelled = self._stat_card(container, 3, "Cancelled", COLOR_CANCELLED, "✕")

    def _stat_card(self, parent, column, title, color, glyph):
        card = create_card(parent, padding=CARD_PADDING, highlightthickness=1, highlightbackground=BORDER)
        card.grid(row=0, column=column, sticky="nsew", padx=(0, 0 if column == 3 else 12))

        icon = tk.Canvas(card, width=46, height=46, bg=CARD_BG, highlightthickness=0)
        icon.create_oval(1, 1, 45, 45, fill=color, outline="")
        icon.create_text(23, 23, text=glyph, fill=TEXT_LIGHT, font=(FONT_FAMILY, 16, "bold"))
        icon.pack(side="left", padx=(0, 14))

        text_box = tk.Frame(card, bg=CARD_BG)
        text_box.pack(side="left")
        tk.Label(text_box, text=title, bg=CARD_BG, fg=TEXT_MUTED, font=FONT_NORMAL, anchor="w").pack(anchor="w")
        value = tk.Label(text_box, text="0", bg=CARD_BG, fg=SIDEBAR_BG, font=(FONT_FAMILY, 22, "bold"), anchor="w")
        value.pack(anchor="w")
        return value

    def _build_toolbar(self):
        toolbar = tk.Frame(self.body, bg=MAIN_BG)
        toolbar.pack(fill="x", pady=(0, 16))

        search_frame, self.search_entry = create_search_bar(toolbar, SEARCH_PLACEHOLDER, self._on_search)
        search_frame.pack(side="left", fill="x", expand=True, padx=(0, 12))
        self.search_entry.bind("<KeyRelease>", self._on_search_typing, add="+")

        status_card = create_card(toolbar, padding=8, highlightthickness=1, highlightbackground=BORDER)
        status_card.pack(side="left", padx=(0, 12))
        status_frame, self.status_combo = create_combobox(status_card, "Status", [ALL_STATUSES] + STATUSES, width=16)
        status_frame.pack()
        self.status_combo.set(ALL_STATUSES)
        self.status_combo.bind("<<ComboboxSelected>>", self._on_filter_changed)

        equipment_card = create_card(toolbar, padding=8, highlightthickness=1, highlightbackground=BORDER)
        equipment_card.pack(side="left", padx=(0, 12))
        equipment_frame, self.equipment_combo = create_combobox(equipment_card, "Equipment", [ALL_EQUIPMENT], width=20)
        equipment_frame.pack()
        self.equipment_combo.set(ALL_EQUIPMENT)
        self.equipment_combo.bind("<<ComboboxSelected>>", self._on_filter_changed)

        create_secondary_button(toolbar, "↻  Reset Filters", self.reset_filters).pack(side="left", padx=(0, 12), ipady=4)
        create_primary_button(toolbar, "+  New Reservation", self.open_new_reservation).pack(side="left", ipady=4)

    def _build_table_card(self):
        card = create_card(self.body, padding=CARD_PADDING, highlightthickness=1, highlightbackground=BORDER)
        card.pack(fill="both", expand=True)

        tk.Label(card, text="▤  Reservations List", bg=CARD_BG, fg=SIDEBAR_BG, font=FONT_SUBTITLE, anchor="w").pack(fill="x", pady=(0, 12))

        columns = ("number", "user", "equipment", "start", "end", "status", "actions")
        headings = ("#", "User", "Equipment", "Start Time", "End Time", "Status", "Actions")
        table_frame, self.tree = create_data_table(card, columns, headings, height=PAGE_SIZE)
        table_frame.pack(fill="both", expand=True)

        widths = {"number": 50, "user": 170, "equipment": 170, "start": 170, "end": 170, "status": 130, "actions": 90}
        for name, width in widths.items():
            self.tree.column(name, width=width, anchor="center" if name in ("number", "status", "actions") else "w")

        self._style_table()
        apply_status_badges(self.tree, "status")

        self.tree.bind("<ButtonRelease-1>", self._on_tree_click)
        self.tree.bind("<Double-1>", self._on_tree_double_click)
        self.tree.bind("<Motion>", self._on_tree_motion)

        footer = tk.Frame(card, bg=CARD_BG)
        footer.pack(fill="x", pady=(12, 0))
        self.footer_label = tk.Label(footer, text="", bg=CARD_BG, fg=TEXT_MUTED, font=FONT_NORMAL)
        self.footer_label.pack(side="left")
        self.pager = tk.Frame(footer, bg=CARD_BG)
        self.pager.pack(side="right")

    def _style_table(self):
        style = ttk.Style(self.tree)
        style.theme_use("clam")
        style.configure("LabShare.Treeview", background=CARD_BG, fieldbackground=CARD_BG, foreground=SIDEBAR_BG, font=FONT_NORMAL, borderwidth=0, rowheight=38)
        style.configure("LabShare.Treeview.Heading", background=SKELETON, foreground=SIDEBAR_BG, font=(FONT_FAMILY, 10, "bold"), relief="flat", padding=(8, 10))
        style.map("LabShare.Treeview", background=[("selected", "#e8efff")], foreground=[("selected", SIDEBAR_BG)])
        self.tree.configure(style="LabShare.Treeview")

    def reload(self):
        service = self.reservation_service
        try:
            reservations = service.get_all_reservations() if self.is_admin else service.get_user_reservations(self.user_id)
        except Exception as exc:
            messagebox.showerror("Error", f"Could not load reservations.\n\n{exc}")
            reservations = []

        try:
            self.equipment_options = service.get_equipment_options()
        except Exception:
            self.equipment_options = []

        equipment_names = {_val(item, "id"): _val(item, "name", "") for item in self.equipment_options}
        self.rows = []

        for res in reservations:
            user_id = _val(res, "user_id")
            equipment_id = _val(res, "equipment_id")
            if user_id not in self._user_names:
                try:
                    self._user_names[user_id] = service.get_user_name(user_id)
                except Exception:
                    self._user_names[user_id] = f"User #{user_id}"
            if equipment_id not in equipment_names:
                try:
                    equipment_names[equipment_id] = service.get_equipment_name(equipment_id)
                except Exception:
                    equipment_names[equipment_id] = f"Equipment #{equipment_id}"

            self.rows.append({
                "id": _val(res, "id", _val(res, "reservation_id")),
                "user_id": user_id,
                "user": self._user_names[user_id],
                "equipment_id": equipment_id,
                "equipment": equipment_names[equipment_id],
                "start": _val(res, "start_time", ""),
                "end": _val(res, "end_time", ""),
                "status": _val(res, "status", ""),
                "purpose": _val(res, "purpose", "") or "",
                "reason": _val(res, "rejection_reason", "") or "",
            })

        self.equipment_combo.configure(values=[ALL_EQUIPMENT] + sorted({name for name in equipment_names.values() if name}))
        self._update_stats()
        self.apply_filters(keep_page=True)

    def _update_stats(self):
        count = lambda s: sum(1 for r in self.rows if r["status"] == s)
        self.stat_total.configure(text=str(len(self.rows)))
        self.stat_pending.configure(text=str(count("Pending")))
        self.stat_approved.configure(text=str(count("Approved")))
        self.stat_cancelled.configure(text=str(count("Cancelled")))

    def apply_filters(self, keep_page=False):
        status = self.status_combo.get()
        equipment = self.equipment_combo.get()
        query = self.search_text.lower()
        result = []

        for row in self.rows:
            if status != ALL_STATUSES and row["status"] != status:
                continue
            if equipment != ALL_EQUIPMENT and row["equipment"] != equipment:
                continue
            if query:
                haystack = " ".join(str(row[key]) for key in ("id", "user", "equipment", "status", "purpose")).lower()
                if query not in haystack:
                    continue
            result.append(row)

        self.filtered = result
        if not keep_page:
            self.current_page = 1
        self.render_page()

    def _on_search(self, text):
        self.search_text = text
        self.apply_filters()

    def _on_search_typing(self, _event=None):
        text = self.search_entry.get().strip()
        self._on_search("" if text == SEARCH_PLACEHOLDER else text)

    def _on_filter_changed(self, _event=None):
        self.apply_filters()

    def reset_filters(self):
        self.status_combo.set(ALL_STATUSES)
        self.equipment_combo.set(ALL_EQUIPMENT)
        self.search_entry.delete(0, "end")
        self.search_entry.insert(0, SEARCH_PLACEHOLDER)
        self.search_entry.configure(fg=TEXT_MUTED)
        self.search_text = ""
        self.apply_filters()

    def _total_pages(self):
        return max(1, -(-len(self.filtered) // PAGE_SIZE))

    def render_page(self):
        total_pages = self._total_pages()
        self.current_page = min(self.current_page, total_pages)
        start = (self.current_page - 1) * PAGE_SIZE
        self.page_rows = self.filtered[start:start + PAGE_SIZE]

        values = [
            (row["id"], row["user"], row["equipment"], format_datetime(row["start"]), format_datetime(row["end"]), row["status"], "View  ›")
            for row in self.page_rows
        ]
        populate_data_table(self.tree, values)

        total = len(self.filtered)
        self.footer_label.configure(text="No reservations found" if total == 0 else f"Showing {start + 1}–{start + len(self.page_rows)} of {total} reservations")
        self._render_pagination(total_pages)

    def _render_pagination(self, total_pages):
        for widget in self.pager.winfo_children():
            widget.destroy()

        def add(text, page, active=False, enabled=True):
            button = tk.Button(
                self.pager, text=text, width=3, relief="flat", bd=0, font=FONT_NORMAL,
                bg=ACTIVE_BG if active else CARD_BG, fg=TEXT_LIGHT if active else SIDEBAR_BG,
                highlightthickness=1, highlightbackground=ACTIVE_BG if active else BORDER,
                cursor="hand2" if enabled else "arrow", state="normal" if enabled else "disabled",
                command=lambda: self.go_to_page(page),
            )
            button.pack(side="left", padx=3, ipady=3)

        add("‹", self.current_page - 1, enabled=self.current_page > 1)
        first = max(1, self.current_page - 2)
        last = min(total_pages, first + 4)
        first = max(1, last - 4)
        for page in range(first, last + 1):
            add(str(page), page, active=(page == self.current_page))
        add("›", self.current_page + 1, enabled=self.current_page < total_pages)

    def go_to_page(self, page):
        self.current_page = max(1, min(page, self._total_pages()))
        self.render_page()

    def _row_from_event(self, event):
        item_id = self.tree.identify_row(event.y)
        if not item_id:
            return None
        index = self.tree.index(item_id)
        return self.page_rows[index] if 0 <= index < len(self.page_rows) else None

    def _on_tree_click(self, event):
        if self.tree.identify_region(event.x, event.y) == "cell" and self.tree.identify_column(event.x) == "#7":
            row = self._row_from_event(event)
            if row:
                self.open_details(row)

    def _on_tree_double_click(self, event):
        row = self._row_from_event(event)
        if row:
            self.open_details(row)

    def _on_tree_motion(self, event):
        over_actions = self.tree.identify_region(event.x, event.y) == "cell" and self.tree.identify_column(event.x) == "#7"
        self.tree.configure(cursor="hand2" if over_actions else "")

    def _modal(self, title, width, height):
        win = tk.Toplevel(self)
        win.title(title)
        win.configure(bg=MAIN_BG)
        win.resizable(False, False)
        win.transient(self.winfo_toplevel())
        root = self.winfo_toplevel()
        x = root.winfo_rootx() + (root.winfo_width() - width) // 2
        y = root.winfo_rooty() + (root.winfo_height() - height) // 2
        win.geometry(f"{width}x{height}+{max(x, 0)}+{max(y, 0)}")
        win.grab_set()
        win.focus_set()
        return win

    def open_details(self, row):
        actions = self._available_actions(row)
        win = self._modal(f"Reservation #{row['id']}", 480, 420 + (40 if row["reason"] else 0))
        card = create_card(win, padding=20, highlightthickness=1, highlightbackground=BORDER)
        card.pack(fill="both", expand=True, padx=20, pady=20)

        top = tk.Frame(card, bg=CARD_BG)
        top.pack(fill="x", pady=(0, 14))
        tk.Label(top, text=f"Reservation #{row['id']}", bg=CARD_BG, fg=SIDEBAR_BG, font=FONT_SUBTITLE).pack(side="left")
        create_status_badge(top, row["status"]).pack(side="right")

        details = [
            ("User", row["user"]),
            ("Equipment", row["equipment"]),
            ("Start Time", format_datetime(row["start"])),
            ("End Time", format_datetime(row["end"])),
            ("Purpose", row["purpose"] or "—"),
        ]
        if row["reason"]:
            details.append(("Rejection Reason", row["reason"]))

        grid = tk.Frame(card, bg=CARD_BG)
        grid.pack(fill="x")
        for index, (label, value) in enumerate(details):
            tk.Label(grid, text=label, bg=CARD_BG, fg=TEXT_MUTED, font=FONT_NORMAL, anchor="nw", width=16).grid(row=index, column=0, sticky="nw", pady=5)
            tk.Label(grid, text=value, bg=CARD_BG, fg=SIDEBAR_BG, font=FONT_NORMAL, anchor="w", justify="left", wraplength=250).grid(row=index, column=1, sticky="nw", pady=5)

        buttons = tk.Frame(card, bg=CARD_BG)
        buttons.pack(side="bottom", fill="x", pady=(18, 0))
        create_secondary_button(buttons, "Close", win.destroy).pack(side="right", padx=(8, 0))

        for label, action in reversed(actions):
            maker = create_primary_button if action in ("approve", "complete") else create_danger_button
            maker(buttons, label, lambda a=action: self._perform(win, row, a)).pack(side="right", padx=(8, 0))

    def _available_actions(self, row):
        status = row["status"]
        actions = []
        if self.is_admin:
            if status == "Pending":
                actions += [("Approve", "approve"), ("Reject", "reject")]
            if status == "Approved":
                actions.append(("Mark Completed", "complete"))
            if status in ("Pending", "Approved"):
                actions.append(("Cancel Reservation", "cancel"))
        elif status in ("Pending", "Approved") and row["user_id"] == self.user_id:
            actions.append(("Cancel Reservation", "cancel"))
        return actions

    def _perform(self, win, row, action):
        service = self.reservation_service
        rid = row["id"]
        try:
            if action == "approve":
                service.approve(rid, self.user_id)
            elif action == "reject":
                reason = self._ask_reason(win)
                if reason is None:
                    return
                service.reject(rid, self.user_id, reason)
            elif action == "complete":
                service.complete(rid, self.user_id)
            elif action == "cancel":
                if not messagebox.askyesno("Cancel Reservation", "Are you sure you want to cancel this reservation?", parent=win):
                    return
                service.cancel(rid, self.user_id)
        except Exception as exc:
            messagebox.showerror("Action failed", str(exc), parent=win)
            return

        win.destroy()
        self.reload()

    def _ask_reason(self, _parent):
        win = self._modal("Reject Reservation", 420, 280)
        result = {"value": None}
        card = create_card(win, padding=20, highlightthickness=1, highlightbackground=BORDER)
        card.pack(fill="both", expand=True, padx=20, pady=20)

        tk.Label(card, text="Rejection reason", bg=CARD_BG, fg=SIDEBAR_BG, font=FONT_MEDIUM, anchor="w").pack(fill="x", pady=(0, 8))
        text = tk.Text(card, height=5, font=FONT_NORMAL, relief="solid", bd=1, highlightthickness=0, wrap="word")
        text.pack(fill="both", expand=True)
        text.focus_set()

        def submit():
            value = text.get("1.0", "end").strip()
            if not value:
                messagebox.showwarning("Required", "Please enter a rejection reason.", parent=win)
                return
            result["value"] = value
            win.destroy()

        buttons = tk.Frame(card, bg=CARD_BG)
        buttons.pack(fill="x", pady=(14, 0))
        create_danger_button(buttons, "Reject", submit).pack(side="right")
        create_secondary_button(buttons, "Cancel", win.destroy).pack(side="right", padx=(0, 8))
        self.wait_window(win)
        return result["value"]

    def open_new_reservation(self):
        available = [item for item in self.equipment_options if _val(item, "status") == "Available"]
        if not available:
            messagebox.showinfo("No equipment", "There is no available equipment to reserve right now.")
            return

        win = self._modal("New Reservation", 480, 600)
        card = create_card(win, padding=20, highlightthickness=1, highlightbackground=BORDER)
        card.pack(fill="both", expand=True, padx=20, pady=20)

        tk.Label(card, text="New Reservation", bg=CARD_BG, fg=SIDEBAR_BG, font=FONT_SUBTITLE, anchor="w").pack(fill="x", pady=(0, 14))

        options = {f"{_val(item, 'name')}  (#{_val(item, 'id')})": _val(item, "id") for item in available}
        equipment_frame, equipment_box = create_combobox(card, "Equipment", list(options.keys()))
        equipment_frame.pack(fill="x", pady=(0, 10))
        equipment_box.current(0)

        start = (datetime.now() + timedelta(hours=1)).replace(minute=0, second=0, microsecond=0)
        end = start + timedelta(hours=2)

        def date_time_row(label, default):
            row = tk.Frame(card, bg=CARD_BG)
            row.pack(fill="x", pady=(0, 10))
            date_frame, date_entry = create_text_input(row, f"{label} Date (YYYY-MM-DD)")
            date_frame.pack(side="left", fill="x", expand=True, padx=(0, 10))
            date_entry.insert(0, default.strftime(INPUT_DATE))
            time_frame, time_entry = create_text_input(row, "Time (HH:MM)", width=10)
            time_frame.pack(side="left")
            time_entry.insert(0, default.strftime(INPUT_TIME))
            return date_entry, time_entry

        start_date, start_time = date_time_row("Start", start)
        end_date, end_time = date_time_row("End", end)

        tk.Label(card, text="Purpose", bg=CARD_BG, fg=SIDEBAR_BG, font=FONT_NORMAL, anchor="w").pack(fill="x", pady=(0, 5))
        purpose = tk.Text(card, height=4, font=FONT_NORMAL, relief="solid", bd=1, highlightthickness=0, wrap="word")
        purpose.pack(fill="x")

        def build_time(date_widget, time_widget, label):
            raw = f"{date_widget.get().strip()} {time_widget.get().strip()}"
            try:
                parsed = datetime.strptime(raw, f"{INPUT_DATE} {INPUT_TIME}")
            except ValueError:
                raise ValueError(f"{label} is invalid. Use YYYY-MM-DD and HH:MM.")
            return parsed.strftime(DATETIME_FORMAT)

        def submit():
            try:
                start_value = build_time(start_date, start_time, "Start time")
                end_value = build_time(end_date, end_time, "End time")
                selected = options.get(equipment_box.get())
                if selected is None:
                    raise ValueError("Please select valid equipment.")
                self.reservation_service.create_reservation(self.user_id, selected, start_value, end_value, purpose.get("1.0", "end").strip())
            except Exception as exc:
                messagebox.showerror("Could not create reservation", str(exc), parent=win)
                return

            win.destroy()
            self.reload()
            messagebox.showinfo("Success", "Reservation created successfully.")

        buttons = tk.Frame(card, bg=CARD_BG)
        buttons.pack(side="bottom", fill="x")
        create_primary_button(buttons, "Create Reservation", submit).pack(side="right")
        create_secondary_button(buttons, "Cancel", win.destroy).pack(side="right", padx=(0, 8))


if __name__ == "__main__":
    root = tk.Tk()
    root.geometry("1180x760")
    root.title("LabShare - Reservations")
    ReservationsView(root, DummyUser(user_id=1, admin=True), DummyReservationService())
    root.mainloop()