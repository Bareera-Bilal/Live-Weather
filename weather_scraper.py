# import tkinter as tk
# from tkinter import messagebox, ttk
# import requests
# import csv
# from datetime import datetime
# import matplotlib.pyplot as plt
# import matplotlib.dates as mdates
# from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
# import threading
# import time
 
# # ── Config ────────────────────────────────────────────────────
# FILE_NAME = "weather_history.csv"
 
# WEATHER_ICONS = {
#     "sunny": "☀️", "clear": "☀️", "partly cloudy": "⛅", "cloudy": "☁️",
#     "overcast": "☁️", "mist": "🌫️", "fog": "🌫️", "rain": "🌧️",
#     "drizzle": "🌦️", "shower": "🌦️", "snow": "❄️", "sleet": "🌨️",
#     "thunder": "⛈️", "storm": "⛈️", "blizzard": "🌨️", "hail": "🌨️",
#     "wind": "🌬️", "tornado": "🌪️", "hurricane": "🌀", "hot": "🥵",
#     "cold": "🥶", "freezing": "🥶",
# }
 
# DARK_THEME = {
#     "bg":          "#0d1117",
#     "card":        "#161b22",
#     "card2":       "#1c2333",
#     "accent":      "#58a6ff",
#     "accent2":     "#3fb950",
#     "accent3":     "#f78166",
#     "text":        "#e6edf3",
#     "subtext":     "#8b949e",
#     "border":      "#30363d",
#     "highlight":   "#1f6feb",
#     "btn_bg":      "#21262d",
#     "btn_hover":   "#30363d",
#     "entry_bg":    "#0d1117",
#     "entry_fg":    "#e6edf3",
#     "loader":      "#58a6ff",
#     "chart_bg":    "#0d1117",
#     "chart_line":  "#58a6ff",
#     "chart_fill":  "#1f6feb",
# }
 
# LIGHT_THEME = {
#     "bg":          "#f0f4f8",
#     "card":        "#ffffff",
#     "card2":       "#f8fafc",
#     "accent":      "#2563eb",
#     "accent2":     "#16a34a",
#     "accent3":     "#dc2626",
#     "text":        "#0f172a",
#     "subtext":     "#64748b",
#     "border":      "#e2e8f0",
#     "highlight":   "#3b82f6",
#     "btn_bg":      "#e2e8f0",
#     "btn_hover":   "#cbd5e1",
#     "entry_bg":    "#ffffff",
#     "entry_fg":    "#0f172a",
#     "loader":      "#2563eb",
#     "chart_bg":    "#ffffff",
#     "chart_line":  "#2563eb",
#     "chart_fill":  "#93c5fd",
# }
 
# current_theme = DARK_THEME
# is_dark = True
 
# # ── Utility ───────────────────────────────────────────────────
# def get_icon(condition: str) -> str:
#     cond = condition.lower()
#     for key, icon in WEATHER_ICONS.items():
#         if key in cond:
#             return icon
#     return "🌡️"
 
# def update_widget_colors(widget, T):
#     """Recursively recolor all widgets."""
#     try:
#         cls = widget.winfo_class()
#         if cls in ("Frame", "Toplevel", "Tk"):
#             widget.configure(bg=T["bg"])
#         elif cls == "Label":
#             widget.configure(bg=widget.cget("bg") if widget.cget("bg") == T["card"] else T["bg"],
#                              fg=widget.cget("fg") or T["text"])
#         elif cls == "Entry":
#             widget.configure(bg=T["entry_bg"], fg=T["entry_fg"], insertbackground=T["text"])
#         elif cls == "Button":
#             widget.configure(bg=T["btn_bg"], fg=T["text"], activebackground=T["btn_hover"])
#         elif cls == "Text":
#             widget.configure(bg=T["card"], fg=T["text"], insertbackground=T["text"])
#         elif cls == "Canvas":
#             widget.configure(bg=T["bg"])
#     except Exception:
#         pass
#     for child in widget.winfo_children():
#         update_widget_colors(child, T)
 
 
# # ══════════════════════════════════════════════════════════════
# #  APP CLASS
# # ══════════════════════════════════════════════════════════════
# class WeatherApp:
#     def __init__(self, root: tk.Tk):
#         self.root = root
#         self.root.title("AtmosView · Live Weather")
#         self.root.geometry("780x900")
#         self.root.resizable(True, True)
#         self.root.configure(bg=current_theme["bg"])
 
#         # Load fonts via tk font module
#         from tkinter import font as tkfont
#         self.fonts = {
#             "display":  tkfont.Font(family="Georgia",       size=26, weight="bold"),
#             "heading":  tkfont.Font(family="Georgia",       size=14, weight="bold"),
#             "body":     tkfont.Font(family="Courier New",   size=11),
#             "small":    tkfont.Font(family="Courier New",   size=9),
#             "icon":     tkfont.Font(family="Segoe UI Emoji",size=40),
#             "icon_sm":  tkfont.Font(family="Segoe UI Emoji",size=20),
#             "mono":     tkfont.Font(family="Courier New",   size=10),
#             "btn":      tkfont.Font(family="Courier New",   size=10, weight="bold"),
#         }
 
#         self._build_ui()
#         self._start_clock()
 
#     # ── Build UI ──────────────────────────────────────────────
#     def _build_ui(self):
#         T = current_theme
 
#         # Top bar: logo + clock + toggle
#         self.top_bar = tk.Frame(self.root, bg=T["bg"], height=60)
#         self.top_bar.pack(fill="x", padx=20, pady=(16, 0))
 
#         self.logo_lbl = tk.Label(self.top_bar, text="◈ LIVE WEATHER",
#                                  font=self.fonts["display"], fg=T["accent"], bg=T["bg"])
#         self.logo_lbl.pack(side="left")
 
#         self.toggle_btn = tk.Button(self.top_bar, text="☀  Light" if is_dark else "☾  Dark",
#                                     font=self.fonts["btn"], fg=T["subtext"], bg=T["card"],
#                                     relief="flat", bd=0, padx=12, pady=6,
#                                     cursor="hand2", command=self._toggle_theme)
#         self.toggle_btn.pack(side="right", padx=(0, 4))
 
#         self.clock_lbl = tk.Label(self.top_bar, text="", font=self.fonts["mono"],
#                                   fg=T["subtext"], bg=T["bg"])
#         self.clock_lbl.pack(side="right", padx=16)
 
#         # Thin separator
#         self._sep(self.root, T)
 
#         # Search card
#         self.search_card = tk.Frame(self.root, bg=T["card"], bd=0,
#                                     highlightthickness=1, highlightbackground=T["border"])
#         self.search_card.pack(fill="x", padx=20, pady=12)
 
#         inner = tk.Frame(self.search_card, bg=T["card"])
#         inner.pack(fill="x", padx=16, pady=14)
 
#         tk.Label(inner, text="LOCATION", font=self.fonts["small"],
#                  fg=T["subtext"], bg=T["card"]).pack(anchor="w")
 
#         row = tk.Frame(inner, bg=T["card"])
#         row.pack(fill="x", pady=(4, 0))
 
#         self.city_entry = tk.Entry(row, font=self.fonts["body"], bg=T["entry_bg"],
#                                    fg=T["entry_fg"], insertbackground=T["text"],
#                                    relief="flat", bd=0, highlightthickness=1,
#                                    highlightbackground=T["border"],
#                                    highlightcolor=T["accent"])
#         self.city_entry.pack(side="left", fill="x", expand=True, ipady=8, ipadx=8)
#         self.city_entry.bind("<Return>", lambda e: self._fetch_threaded())
 
#         self.search_btn = tk.Button(row, text="  ⌕  SEARCH  ",
#                                     font=self.fonts["btn"], fg="#ffffff",
#                                     bg=T["accent"], activebackground=T["highlight"],
#                                     relief="flat", bd=0, padx=14, pady=8,
#                                     cursor="hand2", command=self._fetch_threaded)
#         self.search_btn.pack(side="left", padx=(8, 0))
 
#         self.history_btn = tk.Button(row, text="  ◷  HISTORY  ",
#                                      font=self.fonts["btn"], fg=T["text"],
#                                      bg=T["btn_bg"], activebackground=T["btn_hover"],
#                                      relief="flat", bd=0, padx=14, pady=8,
#                                      cursor="hand2", command=self.show_history)
#         self.history_btn.pack(side="left", padx=(6, 0))
 
#         self.graph_btn = tk.Button(row, text="  ↗  GRAPH  ",
#                                    font=self.fonts["btn"], fg=T["text"],
#                                    bg=T["btn_bg"], activebackground=T["btn_hover"],
#                                    relief="flat", bd=0, padx=14, pady=8,
#                                    cursor="hand2", command=self.show_graph)
#         self.graph_btn.pack(side="left", padx=(6, 0))
 
#         # Loading bar (hidden until fetch)
#         self.progress = ttk.Progressbar(self.root, mode="indeterminate", length=740)
#         self.progress_visible = False
 
#         # Weather icon + temperature hero
#         self.hero_frame = tk.Frame(self.root, bg=T["bg"])
#         self.hero_frame.pack(fill="x", padx=20, pady=(4, 0))
 
#         self.icon_lbl = tk.Label(self.hero_frame, text="", font=self.fonts["icon"],
#                                  fg=T["text"], bg=T["bg"])
#         self.icon_lbl.pack(side="left", padx=(8, 0))
 
#         hero_text = tk.Frame(self.hero_frame, bg=T["bg"])
#         hero_text.pack(side="left", padx=12)
 
#         self.temp_lbl = tk.Label(hero_text, text="— °C",
#                                  font=self.fonts["display"], fg=T["text"], bg=T["bg"])
#         self.temp_lbl.pack(anchor="w")
 
#         self.condition_lbl = tk.Label(hero_text, text="Enter a city to begin",
#                                       font=self.fonts["heading"], fg=T["subtext"], bg=T["bg"])
#         self.condition_lbl.pack(anchor="w")
 
#         self.city_lbl = tk.Label(hero_text, text="",
#                                  font=self.fonts["body"], fg=T["accent"], bg=T["bg"])
#         self.city_lbl.pack(anchor="w")
 
#         # Grid of stat cards: 4 columns × 2 rows
#         self.grid_frame = tk.Frame(self.root, bg=T["bg"])
#         self.grid_frame.pack(fill="x", padx=20, pady=12)
 
#         labels = [
#             ("💧", "Humidity",     "—",  "%"),
#             ("🌬️", "Wind Speed",   "—",  "km/h"),
#             ("🌡️", "Feels Like",   "—",  "°C"),
#             ("👁️", "Visibility",   "—",  "km"),
#             ("🔵", "Pressure",     "—",  "hPa"),
#             ("☀️", "UV Index",     "—",  ""),
#             ("🌅", "Sunrise",      "—",  ""),
#             ("🌇", "Sunset",       "—",  ""),
#         ]
 
#         self.stat_vars = {}
#         for i, (icon, label, val, unit) in enumerate(labels):
#             col = i % 4
#             row = i // 4
#             card = self._stat_card(self.grid_frame, icon, label, val, unit, row, col)
#             self.stat_vars[label] = card
 
#         # Sunrise/Sunset special styling
#         for key in ("Sunrise", "Sunset"):
#             self.stat_vars[key]["val"].configure(fg=T["accent3"])
 
#         # Bottom credits
#         self.credits = tk.Label(self.root, text="Data · wttr.in   |   AtmosView v2.0",
#                                 font=self.fonts["small"], fg=T["subtext"], bg=T["bg"])
#         self.credits.pack(side="bottom", pady=10)
 
#     # ── Stat card builder ─────────────────────────────────────
#     def _stat_card(self, parent, icon, label, val, unit, row, col):
#         T = current_theme
#         frame = tk.Frame(parent, bg=T["card"], bd=0,
#                          highlightthickness=1, highlightbackground=T["border"])
#         frame.grid(row=row, column=col, padx=6, pady=6, sticky="nsew")
#         parent.columnconfigure(col, weight=1)
 
#         inner = tk.Frame(frame, bg=T["card"])
#         inner.pack(fill="both", expand=True, padx=14, pady=12)
 
#         icon_lbl = tk.Label(inner, text=icon, font=self.fonts["icon_sm"],
#                             fg=T["text"], bg=T["card"])
#         icon_lbl.pack(anchor="w")
 
#         lbl = tk.Label(inner, text=label.upper(), font=self.fonts["small"],
#                        fg=T["subtext"], bg=T["card"])
#         lbl.pack(anchor="w", pady=(2, 0))
 
#         val_lbl = tk.Label(inner, text=f"{val} {unit}".strip(), font=self.fonts["heading"],
#                            fg=T["text"], bg=T["card"])
#         val_lbl.pack(anchor="w")
 
#         return {"frame": frame, "val": val_lbl, "unit": unit, "lbl": lbl,
#                 "icon": icon_lbl, "inner": inner}
 
#     def _update_stat(self, key, value):
#         unit = self.stat_vars[key]["unit"]
#         self.stat_vars[key]["val"].configure(text=f"{value} {unit}".strip())
 
#     # ── Separator ─────────────────────────────────────────────
#     def _sep(self, parent, T):
#         sep = tk.Frame(parent, bg=T["border"], height=1)
#         sep.pack(fill="x", padx=20, pady=4)
 
#     # ── Clock ─────────────────────────────────────────────────
#     def _start_clock(self):
#         self._tick()
 
#     def _tick(self):
#         now = datetime.now().strftime("  %A, %d %b %Y   %H:%M:%S  ")
#         self.clock_lbl.configure(text=now)
#         self.root.after(1000, self._tick)
 
#     # ── Theme toggle ──────────────────────────────────────────
#     def _toggle_theme(self):
#         global current_theme, is_dark
#         is_dark = not is_dark
#         current_theme = DARK_THEME if is_dark else LIGHT_THEME
#         T = current_theme
 
#         self.root.configure(bg=T["bg"])
#         self.toggle_btn.configure(text="☀  Light" if is_dark else "☾  Dark",
#                                   fg=T["subtext"], bg=T["card"])
 
#         # Recolor manually for key widgets
#         for w in [self.top_bar, self.hero_frame, self.grid_frame]:
#             w.configure(bg=T["bg"])
 
#         self.logo_lbl.configure(fg=T["accent"], bg=T["bg"])
#         self.clock_lbl.configure(fg=T["subtext"], bg=T["bg"])
#         self.credits.configure(fg=T["subtext"], bg=T["bg"])
#         self.temp_lbl.configure(fg=T["text"], bg=T["bg"])
#         self.condition_lbl.configure(fg=T["subtext"], bg=T["bg"])
#         self.city_lbl.configure(fg=T["accent"], bg=T["bg"])
#         self.icon_lbl.configure(bg=T["bg"])
 
#         self.search_card.configure(bg=T["card"], highlightbackground=T["border"])
#         self.search_btn.configure(bg=T["accent"], activebackground=T["highlight"])
#         self.history_btn.configure(bg=T["btn_bg"], fg=T["text"],
#                                    activebackground=T["btn_hover"])
#         self.graph_btn.configure(bg=T["btn_bg"], fg=T["text"],
#                                  activebackground=T["btn_hover"])
#         self.city_entry.configure(bg=T["entry_bg"], fg=T["entry_fg"],
#                                   insertbackground=T["text"],
#                                   highlightbackground=T["border"],
#                                   highlightcolor=T["accent"])
 
#         for child in self.search_card.winfo_children():
#             child.configure(bg=T["card"])
#             for sub in child.winfo_children():
#                 try:
#                     sub.configure(bg=T["card"])
#                     for sub2 in sub.winfo_children():
#                         try:
#                             sub2.configure(bg=T["card"], fg=T["subtext"])
#                         except Exception:
#                             pass
#                 except Exception:
#                     pass
 
#         for key, widgets in self.stat_vars.items():
#             widgets["frame"].configure(bg=T["card"], highlightbackground=T["border"])
#             widgets["inner"].configure(bg=T["card"])
#             widgets["icon"].configure(bg=T["card"], fg=T["text"])
#             widgets["lbl"].configure(bg=T["card"], fg=T["subtext"])
#             widgets["val"].configure(bg=T["card"], fg=T["text"])
 
#         for k in ("Sunrise", "Sunset"):
#             self.stat_vars[k]["val"].configure(fg=T["accent3"])
 
#     # ── Fetch weather (threaded) ───────────────────────────────
#     def _fetch_threaded(self):
#         city = self.city_entry.get().strip()
#         if not city:
#             messagebox.showerror("Error", "Please enter a city name.")
#             return
#         self._loader_start()
#         thread = threading.Thread(target=self._fetch_weather, args=(city,), daemon=True)
#         thread.start()
 
#     def _loader_start(self):
#         self.search_btn.configure(state="disabled", text="  ⟳  Loading…")
#         self.progress.pack(padx=20, pady=(0, 6))
#         self.progress.start(12)
 
#     def _loader_stop(self):
#         self.progress.stop()
#         self.progress.pack_forget()
#         self.search_btn.configure(state="normal", text="  ⌕  SEARCH  ")
 
#     def _fetch_weather(self, city: str):
#         url = f"https://wttr.in/{city}?format=j1"
#         try:
#             resp = requests.get(url, timeout=12)
#             resp.raise_for_status()
#             data = resp.json()
#             self.root.after(0, lambda: self._update_ui(city, data))
#         except requests.exceptions.RequestException as e:
#             self.root.after(0, lambda: messagebox.showerror("Network Error", str(e)))
#         except (KeyError, ValueError) as e:
#             self.root.after(0, lambda: messagebox.showerror("Parse Error", str(e)))
#         finally:
#             self.root.after(0, self._loader_stop)
 
#     def _update_ui(self, city: str, data: dict):
#         T = current_theme
#         cond_obj = data["current_condition"][0]
#         weather_obj = data["weather"][0]
 
#         temp      = cond_obj["temp_C"]
#         feels     = cond_obj["FeelsLikeC"]
#         humidity  = cond_obj["humidity"]
#         wind      = cond_obj["windspeedKmph"]
#         vis       = cond_obj["visibility"]
#         pressure  = cond_obj["pressure"]
#         uv        = cond_obj.get("uvIndex", "—")
#         condition = cond_obj["weatherDesc"][0]["value"]
 
#         sunrise = weather_obj["astronomy"][0]["sunrise"]
#         sunset  = weather_obj["astronomy"][0]["sunset"]
 
#         icon = get_icon(condition)
 
#         # Hero
#         self.icon_lbl.configure(text=icon)
#         self.temp_lbl.configure(text=f"{temp} °C")
#         self.condition_lbl.configure(text=condition)
#         self.city_lbl.configure(text=f"📍 {city.title()}")
 
#         # Stat cards
#         self._update_stat("Humidity",   humidity)
#         self._update_stat("Wind Speed", wind)
#         self._update_stat("Feels Like", feels)
#         self._update_stat("Visibility", vis)
#         self._update_stat("Pressure",   pressure)
#         self._update_stat("UV Index",   uv)
#         self._update_stat("Sunrise",    sunrise)
#         self._update_stat("Sunset",     sunset)
 
#         self.save_weather(city, temp, feels, humidity, wind, vis, pressure, uv, condition, sunrise, sunset)
 
#     # ── Save ──────────────────────────────────────────────────
#     def save_weather(self, city, temp, feels, humidity, wind, vis, pressure, uv, condition, sunrise, sunset):
#         date = datetime.now().strftime("%Y-%m-%d %H:%M")
#         with open(FILE_NAME, "a", newline="") as f:
#             writer = csv.writer(f)
#             writer.writerow([date, city, temp, feels, humidity, wind, vis, pressure, uv, condition, sunrise, sunset])
 
#     # ── History ───────────────────────────────────────────────
#     def show_history(self):
#         T = current_theme
#         try:
#             with open(FILE_NAME, "r") as f:
#                 rows = list(csv.reader(f))
#         except FileNotFoundError:
#             messagebox.showinfo("Info", "No search history found.")
#             return
 
#         if not rows:
#             messagebox.showinfo("Info", "History file is empty.")
#             return
 
#         win = tk.Toplevel(self.root)
#         win.title("Search History")
#         win.geometry("900x480")
#         win.configure(bg=T["bg"])
 
#         tk.Label(win, text="◈ Search History", font=self.fonts["heading"],
#                  fg=T["accent"], bg=T["bg"]).pack(pady=(16, 8))
 
#         cols = ("Date", "City", "Temp °C", "Feels °C", "Humidity %",
#                 "Wind km/h", "Vis km", "Pressure hPa", "UV", "Condition", "Sunrise", "Sunset")
 
#         style = ttk.Style()
#         style.theme_use("default")
#         bg, fg, hdr = T["card"], T["text"], T["card2"]
#         style.configure("W.Treeview",
#                         background=bg, foreground=fg,
#                         fieldbackground=bg, rowheight=26,
#                         font=("Courier New", 10))
#         style.configure("W.Treeview.Heading",
#                         background=hdr, foreground=T["accent"],
#                         font=("Courier New", 10, "bold"))
#         style.map("W.Treeview", background=[("selected", T["highlight"])])
 
#         frame = tk.Frame(win, bg=T["bg"])
#         frame.pack(fill="both", expand=True, padx=16, pady=8)
 
#         tree = ttk.Treeview(frame, columns=cols, show="headings",
#                             style="W.Treeview")
#         for c in cols:
#             tree.heading(c, text=c)
#             tree.column(c, width=max(80, len(c) * 9), anchor="center")
 
#         scrollbar = ttk.Scrollbar(frame, orient="vertical", command=tree.yview)
#         tree.configure(yscrollcommand=scrollbar.set)
#         tree.pack(side="left", fill="both", expand=True)
#         scrollbar.pack(side="right", fill="y")
 
#         for row in reversed(rows):
#             tree.insert("", "end", values=row)
 
#     # ── Graph ─────────────────────────────────────────────────
#     def show_graph(self):
#         T = current_theme
#         try:
#             with open(FILE_NAME, "r") as f:
#                 rows = list(csv.reader(f))
#         except FileNotFoundError:
#             messagebox.showinfo("Info", "No data to graph.")
#             return
 
#         if len(rows) < 2:
#             messagebox.showinfo("Info", "Need at least 2 entries for a graph.")
#             return
 
#         dates, temps, feels = [], [], []
#         for row in rows:
#             try:
#                 dates.append(datetime.strptime(row[0], "%Y-%m-%d %H:%M"))
#                 temps.append(float(row[2]))
#                 feels.append(float(row[3]))
#             except (ValueError, IndexError):
#                 continue
 
#         if not dates:
#             messagebox.showinfo("Info", "Could not parse data.")
#             return
 
#         win = tk.Toplevel(self.root)
#         win.title("Temperature Graph")
#         win.geometry("800x480")
#         win.configure(bg=T["bg"])
 
#         tk.Label(win, text="◈ Temperature History",
#                  font=self.fonts["heading"], fg=T["accent"], bg=T["bg"]).pack(pady=(12, 4))
 
#         fig, ax = plt.subplots(figsize=(9, 4.5))
#         fig.patch.set_facecolor(T["chart_bg"])
#         ax.set_facecolor(T["chart_bg"])
 
#         ax.fill_between(dates, temps, alpha=0.18, color=T["chart_fill"])
#         ax.plot(dates, temps, marker="o", color=T["chart_line"],
#                 linewidth=2, markersize=5, label="Temperature °C")
#         ax.fill_between(dates, feels, alpha=0.10, color=T["accent2"])
#         ax.plot(dates, feels, marker="s", color=T["accent2"],
#                 linewidth=1.5, linestyle="--", markersize=4, label="Feels Like °C")
 
#         ax.set_title("Temperature & Feels Like", color=T["text"], fontsize=13)
#         ax.set_xlabel("Date & Time", color=T["subtext"])
#         ax.set_ylabel("°C", color=T["subtext"])
#         ax.tick_params(colors=T["subtext"])
#         ax.xaxis.set_major_formatter(mdates.DateFormatter("%d %b\n%H:%M"))
#         for spine in ax.spines.values():
#             spine.set_edgecolor(T["border"])
#         ax.legend(facecolor=T["card"], edgecolor=T["border"],
#                   labelcolor=T["text"], fontsize=9)
#         fig.tight_layout(pad=1.5)
 
#         canvas = FigureCanvasTkAgg(fig, master=win)
#         canvas.draw()
#         canvas.get_tk_widget().pack(fill="both", expand=True, padx=12, pady=(0, 12))
 
 
# # ══════════════════════════════════════════════════════════════
# #  ENTRY POINT
# # ══════════════════════════════════════════════════════════════
# if __name__ == "__main__":
#     root = tk.Tk()
#     app = WeatherApp(root)
#     root.mainloop()


import tkinter as tk
from tkinter import messagebox, ttk
import requests
import csv
from datetime import datetime
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import threading
import re
 
# ── Config ────────────────────────────────────────────────────
FILE_NAME = "weather_history.csv"
 
WEATHER_ICONS = {
    "sunny": "☀️", "clear": "☀️", "partly cloudy": "⛅", "cloudy": "☁️",
    "overcast": "☁️", "mist": "🌫️", "fog": "🌫️", "rain": "🌧️",
    "drizzle": "🌦️", "shower": "🌦️", "snow": "❄️", "sleet": "🌨️",
    "thunder": "⛈️", "storm": "⛈️", "blizzard": "🌨️", "hail": "🌨️",
    "wind": "🌬️", "tornado": "🌪️", "hurricane": "🌀", "hot": "🥵",
    "cold": "🥶", "freezing": "🥶",
}
 
DARK_THEME = {
    "bg":          "#0d1117",
    "card":        "#161b22",
    "card2":       "#1c2333",
    "accent":      "#58a6ff",
    "accent2":     "#3fb950",
    "accent3":     "#f78166",
    "text":        "#e6edf3",
    "subtext":     "#8b949e",
    "border":      "#30363d",
    "highlight":   "#1f6feb",
    "btn_bg":      "#21262d",
    "btn_hover":   "#30363d",
    "entry_bg":    "#0d1117",
    "entry_fg":    "#e6edf3",
    "loader":      "#58a6ff",
    "chart_bg":    "#0d1117",
    "chart_line":  "#58a6ff",
    "chart_fill":  "#1f6feb",
    "error":       "#f85149",
    "warning":     "#d29922",
}
 
LIGHT_THEME = {
    "bg":          "#f0f4f8",
    "card":        "#ffffff",
    "card2":       "#f8fafc",
    "accent":      "#2563eb",
    "accent2":     "#16a34a",
    "accent3":     "#dc2626",
    "text":        "#0f172a",
    "subtext":     "#64748b",
    "border":      "#e2e8f0",
    "highlight":   "#3b82f6",
    "btn_bg":      "#e2e8f0",
    "btn_hover":   "#cbd5e1",
    "entry_bg":    "#ffffff",
    "entry_fg":    "#0f172a",
    "loader":      "#2563eb",
    "chart_bg":    "#ffffff",
    "chart_line":  "#2563eb",
    "chart_fill":  "#93c5fd",
    "error":       "#dc2626",
    "warning":     "#d97706",
}
 
current_theme = DARK_THEME
is_dark = True
 
# ── Utility ───────────────────────────────────────────────────
def get_icon(condition: str) -> str:
    cond = condition.lower()
    for key, icon in WEATHER_ICONS.items():
        if key in cond:
            return icon
    return "🌡️"
 
def validate_city_name(city: str) -> tuple[bool, str]:
    """
    Validates city name input.
    Returns (is_valid, error_message).
    """
    city = city.strip()
 
    # Check empty input
    if not city:
        return False, "⚠ City name cannot be empty.\nPlease enter a valid city name."
 
    # Check minimum length
    if len(city) < 2:
        return False, f"⚠ '{city}' is too short.\nCity names must be at least 2 characters long."
 
    # Check maximum length
    if len(city) > 100:
        return False, "⚠ Input is too long.\nPlease enter a valid city name (max 100 characters)."
 
    # Check if it's only numbers
    if city.isdigit():
        return False, f"⚠ '{city}' is not a valid city name.\nCity names cannot be only numbers."
 
    # Check for invalid characters (only letters, spaces, hyphens, apostrophes, dots, commas allowed)
    if not re.match(r"^[a-zA-Z\s\-\'\.,'À-ÖØ-öø-ÿ]+$", city):
        invalid_chars = set(re.findall(r"[^a-zA-Z\s\-\'\.,'À-ÖØ-öø-ÿ]", city))
        return False, (
            f"⚠ Invalid characters in city name: {' '.join(invalid_chars)}\n"
            "City names should only contain letters, spaces, hyphens, or apostrophes."
        )
 
    # Check for excessive special characters (e.g., "---" or "...")
    if re.search(r"[\-\'\.]{3,}", city):
        return False, f"⚠ '{city}' doesn't look like a valid city name.\nPlease check your input."
 
    # Check if it's only spaces/special chars (no actual letters)
    if not re.search(r"[a-zA-ZÀ-ÖØ-öø-ÿ]", city):
        return False, f"⚠ '{city}' is not a valid city name.\nPlease enter a name containing letters."
 
    return True, ""
 
 
# ══════════════════════════════════════════════════════════════
#  APP CLASS
# ══════════════════════════════════════════════════════════════
class WeatherApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("AtmosView · Live Weather")
        self.root.geometry("780x960")
        self.root.resizable(True, True)
        self.root.configure(bg=current_theme["bg"])
 
        from tkinter import font as tkfont
        self.fonts = {
            "display":  tkfont.Font(family="Georgia",        size=26, weight="bold"),
            "heading":  tkfont.Font(family="Georgia",        size=14, weight="bold"),
            "body":     tkfont.Font(family="Courier New",    size=11),
            "small":    tkfont.Font(family="Courier New",    size=9),
            "icon":     tkfont.Font(family="Segoe UI Emoji", size=40),
            "icon_sm":  tkfont.Font(family="Segoe UI Emoji", size=20),
            "mono":     tkfont.Font(family="Courier New",    size=10),
            "btn":      tkfont.Font(family="Courier New",    size=10, weight="bold"),
            "error":    tkfont.Font(family="Courier New",    size=10, weight="bold"),
        }
 
        self._build_ui()
        self._start_clock()
 
    # ── Build UI ──────────────────────────────────────────────
    def _build_ui(self):
        T = current_theme
 
        # Top bar
        self.top_bar = tk.Frame(self.root, bg=T["bg"], height=60)
        self.top_bar.pack(fill="x", padx=20, pady=(16, 0))
 
        self.logo_lbl = tk.Label(self.top_bar, text="◈ LIVE WEATHER",
                                 font=self.fonts["display"], fg=T["accent"], bg=T["bg"])
        self.logo_lbl.pack(side="left")
 
        self.toggle_btn = tk.Button(self.top_bar, text="☀  Light" if is_dark else "☾  Dark",
                                    font=self.fonts["btn"], fg=T["subtext"], bg=T["card"],
                                    relief="flat", bd=0, padx=12, pady=6,
                                    cursor="hand2", command=self._toggle_theme)
        self.toggle_btn.pack(side="right", padx=(0, 4))
 
        self.clock_lbl = tk.Label(self.top_bar, text="", font=self.fonts["mono"],
                                  fg=T["subtext"], bg=T["bg"])
        self.clock_lbl.pack(side="right", padx=16)
 
        # Separator
        self._sep(self.root, T)
 
        # Search card
        self.search_card = tk.Frame(self.root, bg=T["card"], bd=0,
                                    highlightthickness=1, highlightbackground=T["border"])
        self.search_card.pack(fill="x", padx=20, pady=12)
 
        inner = tk.Frame(self.search_card, bg=T["card"])
        inner.pack(fill="x", padx=16, pady=14)
 
        tk.Label(inner, text="LOCATION", font=self.fonts["small"],
                 fg=T["subtext"], bg=T["card"]).pack(anchor="w")
 
        row = tk.Frame(inner, bg=T["card"])
        row.pack(fill="x", pady=(4, 0))
 
        self.city_entry = tk.Entry(row, font=self.fonts["body"], bg=T["entry_bg"],
                                   fg=T["entry_fg"], insertbackground=T["text"],
                                   relief="flat", bd=0, highlightthickness=1,
                                   highlightbackground=T["border"],
                                   highlightcolor=T["accent"])
        self.city_entry.pack(side="left", fill="x", expand=True, ipady=8, ipadx=8)
        self.city_entry.bind("<Return>", lambda e: self._fetch_threaded())
        # Clear error on typing
        self.city_entry.bind("<KeyRelease>", lambda e: self._clear_error())
 
        self.search_btn = tk.Button(row, text="  ⌕  SEARCH  ",
                                    font=self.fonts["btn"], fg="#ffffff",
                                    bg=T["accent"], activebackground=T["highlight"],
                                    relief="flat", bd=0, padx=14, pady=8,
                                    cursor="hand2", command=self._fetch_threaded)
        self.search_btn.pack(side="left", padx=(8, 0))
 
        self.history_btn = tk.Button(row, text="  ◷  HISTORY  ",
                                     font=self.fonts["btn"], fg=T["text"],
                                     bg=T["btn_bg"], activebackground=T["btn_hover"],
                                     relief="flat", bd=0, padx=14, pady=8,
                                     cursor="hand2", command=self.show_history)
        self.history_btn.pack(side="left", padx=(6, 0))
 
        self.graph_btn = tk.Button(row, text="  ↗  GRAPH  ",
                                   font=self.fonts["btn"], fg=T["text"],
                                   bg=T["btn_bg"], activebackground=T["btn_hover"],
                                   relief="flat", bd=0, padx=14, pady=8,
                                   cursor="hand2", command=self.show_graph)
        self.graph_btn.pack(side="left", padx=(6, 0))
 
        # ── Inline error banner (hidden by default) ──
        self.error_frame = tk.Frame(self.root, bg=T["card"], bd=0,
                                    highlightthickness=1, highlightbackground=T["error"])
        self.error_icon = tk.Label(self.error_frame, text="✖", font=self.fonts["error"],
                                   fg=T["error"], bg=T["card"], padx=10)
        self.error_icon.pack(side="left")
        self.error_lbl = tk.Label(self.error_frame, text="", font=self.fonts["body"],
                                  fg=T["error"], bg=T["card"], justify="left", pady=10, padx=6)
        self.error_lbl.pack(side="left", fill="x", expand=True)
        # Dismiss button
        self.error_close_btn = tk.Button(self.error_frame, text="✕",
                                         font=self.fonts["btn"], fg=T["subtext"],
                                         bg=T["card"], relief="flat", bd=0,
                                         cursor="hand2", command=self._clear_error,
                                         padx=10)
        self.error_close_btn.pack(side="right")
        # Not packed yet — shown on demand
 
        # Loading bar (hidden until fetch)
        self.progress = ttk.Progressbar(self.root, mode="indeterminate", length=740)
 
        # Weather icon + temperature hero
        self.hero_frame = tk.Frame(self.root, bg=T["bg"])
        self.hero_frame.pack(fill="x", padx=20, pady=(4, 0))
 
        self.icon_lbl = tk.Label(self.hero_frame, text="", font=self.fonts["icon"],
                                 fg=T["text"], bg=T["bg"])
        self.icon_lbl.pack(side="left", padx=(8, 0))
 
        hero_text = tk.Frame(self.hero_frame, bg=T["bg"])
        hero_text.pack(side="left", padx=12)
 
        self.temp_lbl = tk.Label(hero_text, text="— °C",
                                 font=self.fonts["display"], fg=T["text"], bg=T["bg"])
        self.temp_lbl.pack(anchor="w")
 
        self.condition_lbl = tk.Label(hero_text, text="Enter a city to begin",
                                      font=self.fonts["heading"], fg=T["subtext"], bg=T["bg"])
        self.condition_lbl.pack(anchor="w")
 
        self.city_lbl = tk.Label(hero_text, text="",
                                 font=self.fonts["body"], fg=T["accent"], bg=T["bg"])
        self.city_lbl.pack(anchor="w")
 
        # Grid of stat cards
        self.grid_frame = tk.Frame(self.root, bg=T["bg"])
        self.grid_frame.pack(fill="x", padx=20, pady=12)
 
        labels = [
            ("💧", "Humidity",     "—", "%"),
            ("🌬️", "Wind Speed",   "—", "km/h"),
            ("🌡️", "Feels Like",   "—", "°C"),
            ("👁️", "Visibility",   "—", "km"),
            ("🔵", "Pressure",     "—", "hPa"),
            ("☀️", "UV Index",     "—", ""),
            ("🌅", "Sunrise",      "—", ""),
            ("🌇", "Sunset",       "—", ""),
        ]
 
        self.stat_vars = {}
        for i, (icon, label, val, unit) in enumerate(labels):
            col = i % 4
            r   = i // 4
            card = self._stat_card(self.grid_frame, icon, label, val, unit, r, col)
            self.stat_vars[label] = card
 
        for key in ("Sunrise", "Sunset"):
            self.stat_vars[key]["val"].configure(fg=T["accent3"])
 
        self.credits = tk.Label(self.root, text="Data · wttr.in   |   AtmosView v2.1",
                                font=self.fonts["small"], fg=T["subtext"], bg=T["bg"])
        self.credits.pack(side="bottom", pady=10)
 
    # ── Error banner helpers ───────────────────────────────────
    def _show_error(self, message: str, is_warning: bool = False):
        """Display inline error/warning banner below search bar."""
        T = current_theme
        color = T["warning"] if is_warning else T["error"]
        icon  = "⚠" if is_warning else "✖"
 
        self.error_frame.configure(highlightbackground=color, bg=T["card"])
        self.error_icon.configure(text=icon, fg=color, bg=T["card"])
        self.error_lbl.configure(text=message, fg=color, bg=T["card"])
        self.error_close_btn.configure(bg=T["card"], fg=T["subtext"])
 
        # Highlight the entry border red
        self.city_entry.configure(highlightbackground=color, highlightcolor=color)
 
        # Show the banner between search card and hero
        self.error_frame.pack(fill="x", padx=20, pady=(0, 6), after=self.search_card)
 
    def _clear_error(self):
        """Hide the error banner and reset entry border."""
        T = current_theme
        self.error_frame.pack_forget()
        self.city_entry.configure(highlightbackground=T["border"],
                                  highlightcolor=T["accent"])
 
    # ── Stat card builder ─────────────────────────────────────
    def _stat_card(self, parent, icon, label, val, unit, row, col):
        T = current_theme
        frame = tk.Frame(parent, bg=T["card"], bd=0,
                         highlightthickness=1, highlightbackground=T["border"])
        frame.grid(row=row, column=col, padx=6, pady=6, sticky="nsew")
        parent.columnconfigure(col, weight=1)
 
        inner = tk.Frame(frame, bg=T["card"])
        inner.pack(fill="both", expand=True, padx=14, pady=12)
 
        icon_lbl = tk.Label(inner, text=icon, font=self.fonts["icon_sm"],
                            fg=T["text"], bg=T["card"])
        icon_lbl.pack(anchor="w")
 
        lbl = tk.Label(inner, text=label.upper(), font=self.fonts["small"],
                       fg=T["subtext"], bg=T["card"])
        lbl.pack(anchor="w", pady=(2, 0))
 
        val_lbl = tk.Label(inner, text=f"{val} {unit}".strip(), font=self.fonts["heading"],
                           fg=T["text"], bg=T["card"])
        val_lbl.pack(anchor="w")
 
        return {"frame": frame, "val": val_lbl, "unit": unit, "lbl": lbl,
                "icon": icon_lbl, "inner": inner}
 
    def _update_stat(self, key, value):
        unit = self.stat_vars[key]["unit"]
        self.stat_vars[key]["val"].configure(text=f"{value} {unit}".strip())
 
    # ── Separator ─────────────────────────────────────────────
    def _sep(self, parent, T):
        sep = tk.Frame(parent, bg=T["border"], height=1)
        sep.pack(fill="x", padx=20, pady=4)
 
    # ── Clock ─────────────────────────────────────────────────
    def _start_clock(self):
        self._tick()
 
    def _tick(self):
        now = datetime.now().strftime("  %A, %d %b %Y   %H:%M:%S  ")
        self.clock_lbl.configure(text=now)
        self.root.after(1000, self._tick)
 
    # ── Theme toggle ──────────────────────────────────────────
    def _toggle_theme(self):
        global current_theme, is_dark
        is_dark = not is_dark
        current_theme = DARK_THEME if is_dark else LIGHT_THEME
        T = current_theme
 
        self.root.configure(bg=T["bg"])
        self.toggle_btn.configure(text="☀  Light" if is_dark else "☾  Dark",
                                  fg=T["subtext"], bg=T["card"])
 
        for w in [self.top_bar, self.hero_frame, self.grid_frame]:
            w.configure(bg=T["bg"])
 
        self.logo_lbl.configure(fg=T["accent"], bg=T["bg"])
        self.clock_lbl.configure(fg=T["subtext"], bg=T["bg"])
        self.credits.configure(fg=T["subtext"], bg=T["bg"])
        self.temp_lbl.configure(fg=T["text"], bg=T["bg"])
        self.condition_lbl.configure(fg=T["subtext"], bg=T["bg"])
        self.city_lbl.configure(fg=T["accent"], bg=T["bg"])
        self.icon_lbl.configure(bg=T["bg"])
 
        self.search_card.configure(bg=T["card"], highlightbackground=T["border"])
        self.search_btn.configure(bg=T["accent"], activebackground=T["highlight"])
        self.history_btn.configure(bg=T["btn_bg"], fg=T["text"], activebackground=T["btn_hover"])
        self.graph_btn.configure(bg=T["btn_bg"], fg=T["text"], activebackground=T["btn_hover"])
        self.city_entry.configure(bg=T["entry_bg"], fg=T["entry_fg"],
                                  insertbackground=T["text"],
                                  highlightbackground=T["border"],
                                  highlightcolor=T["accent"])
 
        # Recolor error banner
        self.error_frame.configure(bg=T["card"])
        self.error_lbl.configure(bg=T["card"])
        self.error_icon.configure(bg=T["card"])
        self.error_close_btn.configure(bg=T["card"], fg=T["subtext"])
 
        for child in self.search_card.winfo_children():
            child.configure(bg=T["card"])
            for sub in child.winfo_children():
                try:
                    sub.configure(bg=T["card"])
                    for sub2 in sub.winfo_children():
                        try:
                            sub2.configure(bg=T["card"], fg=T["subtext"])
                        except Exception:
                            pass
                except Exception:
                    pass
 
        for key, widgets in self.stat_vars.items():
            widgets["frame"].configure(bg=T["card"], highlightbackground=T["border"])
            widgets["inner"].configure(bg=T["card"])
            widgets["icon"].configure(bg=T["card"], fg=T["text"])
            widgets["lbl"].configure(bg=T["card"], fg=T["subtext"])
            widgets["val"].configure(bg=T["card"], fg=T["text"])
 
        for k in ("Sunrise", "Sunset"):
            self.stat_vars[k]["val"].configure(fg=T["accent3"])
 
    # ── Fetch weather (threaded) ───────────────────────────────
    def _fetch_threaded(self):
        city = self.city_entry.get().strip()
 
        # ── Client-side validation first ──
        valid, err_msg = validate_city_name(city)
        if not valid:
            self._show_error(err_msg)
            self.city_entry.focus_set()
            return
 
        self._clear_error()
        self._loader_start()
        thread = threading.Thread(target=self._fetch_weather, args=(city,), daemon=True)
        thread.start()
 
    def _loader_start(self):
        self.search_btn.configure(state="disabled", text="  ⟳  Loading…")
        self.progress.pack(padx=20, pady=(0, 6))
        self.progress.start(12)
 
    def _loader_stop(self):
        self.progress.stop()
        self.progress.pack_forget()
        self.search_btn.configure(state="normal", text="  ⌕  SEARCH  ")
 
    def _fetch_weather(self, city: str):
        url = f"https://wttr.in/{city}?format=j1"
        try:
            resp = requests.get(url, timeout=12)
 
            # ── HTTP error handling ──
            if resp.status_code == 404:
                self.root.after(0, lambda: self._show_error(
                    f"City not found: \"{city}\"\nPlease check the spelling and try again."
                ))
                return
            if resp.status_code == 400:
                self.root.after(0, lambda: self._show_error(
                    f"Invalid request for \"{city}\".\nPlease enter a valid city name."
                ))
                return
            if resp.status_code == 429:
                self.root.after(0, lambda: self._show_error(
                    "Too many requests. Please wait a moment and try again.", is_warning=True
                ))
                return
            if resp.status_code >= 500:
                self.root.after(0, lambda: self._show_error(
                    f"Weather service is temporarily unavailable (Error {resp.status_code}).\nPlease try again later.",
                    is_warning=True
                ))
                return
 
            resp.raise_for_status()
            data = resp.json()
 
            # ── Validate response structure ──
            if "current_condition" not in data or not data["current_condition"]:
                self.root.after(0, lambda: self._show_error(
                    f"No weather data found for \"{city}\".\nThis location may not be recognized."
                ))
                return
 
            # Check for wttr.in "Unknown location" response
            nearest_area = data.get("nearest_area", [{}])
            if nearest_area and nearest_area[0].get("areaName"):
                area_name = nearest_area[0]["areaName"][0].get("value", "").lower()
                if "unknown" in area_name:
                    self.root.after(0, lambda: self._show_error(
                        f"Unknown location: \"{city}\"\nPlease enter a valid city name."
                    ))
                    return
 
            self.root.after(0, lambda: self._update_ui(city, data))
 
        except requests.exceptions.ConnectionError:
            self.root.after(0, lambda: self._show_error(
                "No internet connection.\nPlease check your network and try again.",
                is_warning=True
            ))
        except requests.exceptions.Timeout:
            self.root.after(0, lambda: self._show_error(
                "Request timed out.\nThe weather service took too long to respond. Try again.",
                is_warning=True
            ))
        except requests.exceptions.RequestException as e:
            self.root.after(0, lambda: self._show_error(
                f"Network error: {str(e)}"
            ))
        except (KeyError, ValueError, IndexError) as e:
            self.root.after(0, lambda: self._show_error(
                f"Failed to read weather data for \"{city}\".\nThe response was unexpected: {str(e)}"
            ))
        finally:
            self.root.after(0, self._loader_stop)
 
    def _update_ui(self, city: str, data: dict):
        T = current_theme
        try:
            cond_obj    = data["current_condition"][0]
            weather_obj = data["weather"][0]
 
            temp      = cond_obj["temp_C"]
            feels     = cond_obj["FeelsLikeC"]
            humidity  = cond_obj["humidity"]
            wind      = cond_obj["windspeedKmph"]
            vis       = cond_obj["visibility"]
            pressure  = cond_obj["pressure"]
            uv        = cond_obj.get("uvIndex", "—")
            condition = cond_obj["weatherDesc"][0]["value"]
            sunrise   = weather_obj["astronomy"][0]["sunrise"]
            sunset    = weather_obj["astronomy"][0]["sunset"]
 
        except (KeyError, IndexError, TypeError) as e:
            self._show_error(f"Unexpected data format for \"{city}\".\nDetails: {str(e)}")
            return
 
        icon = get_icon(condition)
 
        self.icon_lbl.configure(text=icon)
        self.temp_lbl.configure(text=f"{temp} °C")
        self.condition_lbl.configure(text=condition)
        self.city_lbl.configure(text=f"📍 {city.title()}")
 
        self._update_stat("Humidity",   humidity)
        self._update_stat("Wind Speed", wind)
        self._update_stat("Feels Like", feels)
        self._update_stat("Visibility", vis)
        self._update_stat("Pressure",   pressure)
        self._update_stat("UV Index",   uv)
        self._update_stat("Sunrise",    sunrise)
        self._update_stat("Sunset",     sunset)
 
        self.save_weather(city, temp, feels, humidity, wind, vis, pressure, uv, condition, sunrise, sunset)
 
    # ── Save ──────────────────────────────────────────────────
    def save_weather(self, city, temp, feels, humidity, wind, vis, pressure, uv, condition, sunrise, sunset):
        date = datetime.now().strftime("%Y-%m-%d %H:%M")
        try:
            with open(FILE_NAME, "a", newline="") as f:
                writer = csv.writer(f)
                writer.writerow([date, city, temp, feels, humidity, wind, vis, pressure, uv, condition, sunrise, sunset])
        except IOError as e:
            self._show_error(f"Could not save history: {str(e)}", is_warning=True)
 
    # ── History ───────────────────────────────────────────────
    def show_history(self):
        T = current_theme
        try:
            with open(FILE_NAME, "r") as f:
                rows = list(csv.reader(f))
        except FileNotFoundError:
            self._show_error("No search history found yet.\nSearch for a city first!", is_warning=True)
            return
 
        if not rows:
            self._show_error("History file is empty.\nSearch for a city first!", is_warning=True)
            return
 
        win = tk.Toplevel(self.root)
        win.title("Search History")
        win.geometry("900x480")
        win.configure(bg=T["bg"])
 
        tk.Label(win, text="◈ Search History", font=self.fonts["heading"],
                 fg=T["accent"], bg=T["bg"]).pack(pady=(16, 8))
 
        cols = ("Date", "City", "Temp °C", "Feels °C", "Humidity %",
                "Wind km/h", "Vis km", "Pressure hPa", "UV", "Condition", "Sunrise", "Sunset")
 
        style = ttk.Style()
        style.theme_use("default")
        bg, fg, hdr = T["card"], T["text"], T["card2"]
        style.configure("W.Treeview",
                        background=bg, foreground=fg,
                        fieldbackground=bg, rowheight=26,
                        font=("Courier New", 10))
        style.configure("W.Treeview.Heading",
                        background=hdr, foreground=T["accent"],
                        font=("Courier New", 10, "bold"))
        style.map("W.Treeview", background=[("selected", T["highlight"])])
 
        frame = tk.Frame(win, bg=T["bg"])
        frame.pack(fill="both", expand=True, padx=16, pady=8)
 
        tree = ttk.Treeview(frame, columns=cols, show="headings", style="W.Treeview")
        for c in cols:
            tree.heading(c, text=c)
            tree.column(c, width=max(80, len(c) * 9), anchor="center")
 
        scrollbar = ttk.Scrollbar(frame, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)
        tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
 
        for row in reversed(rows):
            tree.insert("", "end", values=row)
 
    # ── Graph ─────────────────────────────────────────────────
    def show_graph(self):
        T = current_theme
        try:
            with open(FILE_NAME, "r") as f:
                rows = list(csv.reader(f))
        except FileNotFoundError:
            self._show_error("No data to graph yet.\nSearch for a city first!", is_warning=True)
            return
 
        if len(rows) < 2:
            self._show_error("Need at least 2 searches to generate a graph.", is_warning=True)
            return
 
        dates, temps, feels = [], [], []
        for row in rows:
            try:
                dates.append(datetime.strptime(row[0], "%Y-%m-%d %H:%M"))
                temps.append(float(row[2]))
                feels.append(float(row[3]))
            except (ValueError, IndexError):
                continue
 
        if not dates:
            self._show_error("Could not parse any valid temperature data.", is_warning=True)
            return
 
        win = tk.Toplevel(self.root)
        win.title("Temperature Graph")
        win.geometry("800x480")
        win.configure(bg=T["bg"])
 
        tk.Label(win, text="◈ Temperature History",
                 font=self.fonts["heading"], fg=T["accent"], bg=T["bg"]).pack(pady=(12, 4))
 
        fig, ax = plt.subplots(figsize=(9, 4.5))
        fig.patch.set_facecolor(T["chart_bg"])
        ax.set_facecolor(T["chart_bg"])
 
        ax.fill_between(dates, temps, alpha=0.18, color=T["chart_fill"])
        ax.plot(dates, temps, marker="o", color=T["chart_line"],
                linewidth=2, markersize=5, label="Temperature °C")
        ax.fill_between(dates, feels, alpha=0.10, color=T["accent2"])
        ax.plot(dates, feels, marker="s", color=T["accent2"],
                linewidth=1.5, linestyle="--", markersize=4, label="Feels Like °C")
 
        ax.set_title("Temperature & Feels Like", color=T["text"], fontsize=13)
        ax.set_xlabel("Date & Time", color=T["subtext"])
        ax.set_ylabel("°C", color=T["subtext"])
        ax.tick_params(colors=T["subtext"])
        ax.xaxis.set_major_formatter(mdates.DateFormatter("%d %b\n%H:%M"))
        for spine in ax.spines.values():
            spine.set_edgecolor(T["border"])
        ax.legend(facecolor=T["card"], edgecolor=T["border"],
                  labelcolor=T["text"], fontsize=9)
        fig.tight_layout(pad=1.5)
 
        canvas = FigureCanvasTkAgg(fig, master=win)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True, padx=12, pady=(0, 12))
 
 
# ══════════════════════════════════════════════════════════════
#  ENTRY POINT
# ══════════════════════════════════════════════════════════════
if __name__ == "__main__":
    root = tk.Tk()
    app = WeatherApp(root)
    root.mainloop()