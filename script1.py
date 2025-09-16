from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.filechooser import FileChooserIconView
from kivy.uix.popup import Popup
from kivy.uix.textinput import TextInput
from kivy.uix.checkbox import CheckBox
import os
import pandas as pd
from excel_cleaner import clean_excel_file

class Script1(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(orientation="vertical", padding=20, spacing=10)

        self.label = Label(text="Upload an Excel file to clean", size_hint=(1, 0.2))
        layout.add_widget(self.label)

        # Upload Button
        upload_btn = Button(
            text="Choose Excel File",
            size_hint=(0.5, 0.1),
            pos_hint={"center_x": 0.5}
        )
        upload_btn.bind(on_press=self.open_file_chooser)
        layout.add_widget(upload_btn)

        # Back Button
        back_btn = Button(
            text="Back to Main Menu",
            size_hint=(0.5, 0.1),
            pos_hint={"center_x": 0.5}
        )
        back_btn.bind(on_press=lambda x: setattr(self.manager, "current", "home"))
        layout.add_widget(back_btn)

        self.add_widget(layout)

    def open_file_chooser(self, instance):
        self.filechooser = FileChooserIconView(filters=["*.xlsx", "*.xls"])
        popup_layout = BoxLayout(orientation="vertical", spacing=10)
        popup_layout.add_widget(self.filechooser)

        select_btn = Button(text="Select", size_hint=(1, 0.2))
        popup_layout.add_widget(select_btn)

        self.popup = Popup(title="Select Excel File", content=popup_layout, size_hint=(0.9, 0.9))
        self.popup.open()

        select_btn.bind(on_press=lambda x: self.load_file(self.filechooser.selection))

    def load_file(self, selection):
        if selection:
            self.input_file = selection[0]
            self.popup.dismiss()
            self.check_duplicate_columns()
        else:
            self.label.text = "No file selected."

    def check_duplicate_columns(self):
        """Detect duplicate columns and ask user which ones to remove"""
        self.df = pd.read_excel(self.input_file)
        self.duplicate_sets = []
        checked = set()

        for i, col1 in enumerate(self.df.columns):
            if col1 in checked:
                continue
            duplicates = [col1]
            for j, col2 in enumerate(self.df.columns):
                if i != j and col2 not in checked:
                    if self.df[col1].equals(self.df[col2]):
                        duplicates.append(col2)
                        checked.add(col2)
            if len(duplicates) > 1:
                self.duplicate_sets.append(duplicates)

        if self.duplicate_sets:
            self.show_duplicate_popup()
        else:
            self.show_column_selection()

    def show_duplicate_popup(self):
        layout = BoxLayout(orientation="vertical", spacing=10)
        layout.add_widget(Label(text="Duplicate Columns Found! Select columns to remove:"))

        self.dup_checks = {}
        for dup_set in self.duplicate_sets:
            for col in dup_set[1:]:
                row = BoxLayout(orientation="horizontal", size_hint_y=None, height=30)
                chk = CheckBox()
                row.add_widget(chk)
                row.add_widget(Label(text=col))
                layout.add_widget(row)
                self.dup_checks[col] = chk

        next_btn = Button(text="Next", size_hint=(1, 0.2))
        layout.add_widget(next_btn)

        self.dup_popup = Popup(title="Remove Duplicate Columns", content=layout, size_hint=(0.9, 0.9))
        self.dup_popup.open()
        next_btn.bind(on_press=self.remove_selected_duplicates)

    def remove_selected_duplicates(self, instance):
        cols_to_remove = [col for col, chk in self.dup_checks.items() if chk.active]
        self.df.drop(columns=cols_to_remove, inplace=True)
        self.dup_popup.dismiss()
        self.show_column_selection()

    def show_column_selection(self):
        cols = self.df.columns.tolist()
        layout = BoxLayout(orientation="vertical", spacing=10)
        layout.add_widget(Label(text="Select columns to keep punctuation:"))

        self.column_checks = {}
        for col in cols:
            row = BoxLayout(orientation="horizontal", size_hint_y=None, height=30)
            chk = CheckBox()
            row.add_widget(chk)
            row.add_widget(Label(text=col))
            layout.add_widget(row)
            self.column_checks[col] = chk

        save_btn = Button(text="Next", size_hint=(1, 0.2))
        layout.add_widget(save_btn)

        self.column_popup = Popup(title="Punctuation Options", content=layout, size_hint=(0.9, 0.9))
        self.column_popup.open()
        save_btn.bind(on_press=self.ask_output_location)

    def ask_output_location(self, instance):
        self.column_popup.dismiss()
        filechooser = FileChooserIconView(path=os.path.expanduser("~/Desktop"), dirselect=True)
        popup_layout = BoxLayout(orientation="vertical", spacing=10)
        popup_layout.add_widget(filechooser)

        self.filename_input = TextInput(text="cleaned_file.xlsx", size_hint=(1, 0.1))
        popup_layout.add_widget(self.filename_input)

        save_btn = Button(text="Save Here", size_hint=(1, 0.2))
        popup_layout.add_widget(save_btn)

        self.save_popup = Popup(title="Select Destination Folder", content=popup_layout, size_hint=(0.9, 0.9))
        self.save_popup.open()

        save_btn.bind(on_press=lambda x: self.clean_and_save(filechooser.path))

    # --- THIS MUST BE INDENTED INSIDE THE CLASS ---
    def clean_and_save(self, folder_path):
        if not self.filename_input.text.strip():
            self.label.text = "Please provide a file name."
            return

        filename = self.filename_input.text.strip()
        if not filename.endswith(".xlsx"):
            filename += ".xlsx"

        punct_columns = [col for col, chk in self.column_checks.items() if chk.active]

        try:
            output_file = clean_excel_file(
                df=self.df,  
                output_folder=folder_path,
                output_name=filename,
                punct_columns=punct_columns
            )
            self.label.text = f"File cleaned and saved at:\n{output_file}"
        except Exception as e:
            self.label.text = f"Error: {str(e)}"

        self.save_popup.dismiss()
