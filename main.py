import customtkinter
import monitor_info
import performance_tests
import sensitivity_calculator

# --- GUI Application ---

class App(customtkinter.CTk):
    def __init__(self):
        super().__init__()

        # --- Window Setup ---
        self.title("Valorant Sensitivity Finder")
        self.geometry("500x480") # Increased height for the new results layout
        self.grid_columnconfigure(0, weight=1)

        # --- App Theme ---
        customtkinter.set_appearance_mode("dark")
        customtkinter.set_default_color_theme("blue")

        # --- Data Storage ---
        self.monitors = monitor_info.get_connected_monitors()
        self.monitor_names = [str(m) for m in self.monitors]
        
        # --- Widget Creation ---
        self.create_setup_frame()
        self.create_results_frame()

        # Show the initial frame
        self.show_setup_frame()

    def create_setup_frame(self):
        """Creates the initial frame for hardware setup."""
        self.setup_frame = customtkinter.CTkFrame(self)
        self.setup_frame.grid_columnconfigure(0, weight=1)

        title_label = customtkinter.CTkLabel(self.setup_frame, text="Hardware Setup", font=customtkinter.CTkFont(size=16, weight="bold"))
        title_label.grid(row=0, column=0, columnspan=2, padx=10, pady=(10, 20))

        # Monitor Selection
        monitor_label = customtkinter.CTkLabel(self.setup_frame, text="Gaming Monitor:")
        monitor_label.grid(row=1, column=0, padx=10, pady=10, sticky="w")
        self.monitor_menu = customtkinter.CTkOptionMenu(self.setup_frame, values=self.monitor_names)
        self.monitor_menu.grid(row=1, column=1, padx=10, pady=10, sticky="ew")

        # DPI Input
        dpi_label = customtkinter.CTkLabel(self.setup_frame, text="Mouse DPI:")
        dpi_label.grid(row=2, column=0, padx=10, pady=10, sticky="w")
        self.dpi_entry = customtkinter.CTkEntry(self.setup_frame, placeholder_text="e.g., 800")
        self.dpi_entry.grid(row=2, column=1, padx=10, pady=10, sticky="ew")

        # Baseline Sensitivity Input
        sens_label = customtkinter.CTkLabel(self.setup_frame, text="Test Sensitivity:")
        sens_label.grid(row=3, column=0, padx=10, pady=10, sticky="w")
        self.sens_entry = customtkinter.CTkEntry(self.setup_frame, placeholder_text="e.g., 0.4")
        self.sens_entry.grid(row=3, column=1, padx=10, pady=10, sticky="ew")

        # Start Button
        self.start_button = customtkinter.CTkButton(self.setup_frame, text="Start Performance Test", command=self.run_test)
        self.start_button.grid(row=4, column=0, columnspan=2, padx=10, pady=(20, 10), sticky="ew")
        
        # Error Label
        self.error_label = customtkinter.CTkLabel(self.setup_frame, text="", text_color="red")
        self.error_label.grid(row=5, column=0, columnspan=2, padx=10, pady=(0, 10))

    def create_results_frame(self):
        """Creates the frame to show results, initially hidden."""
        self.results_frame = customtkinter.CTkFrame(self)
        self.results_frame.grid_columnconfigure(1, weight=1)

        # --- Recommended Sensitivity ---
        rec_sens_title = customtkinter.CTkLabel(self.results_frame, text="Recommended Sensitivity", font=customtkinter.CTkFont(size=16, weight="bold"))
        rec_sens_title.grid(row=0, column=0, columnspan=2, padx=10, pady=(10, 5))

        self.rec_sens_value = customtkinter.CTkLabel(self.results_frame, text="0.000", font=customtkinter.CTkFont(size=36, weight="bold"), text_color="#5DADE2")
        self.rec_sens_value.grid(row=1, column=0, columnspan=2, padx=10, pady=(0, 10))
        
        self.edpi_value = customtkinter.CTkLabel(self.results_frame, text="eDPI: 0", font=customtkinter.CTkFont(size=12))
        self.edpi_value.grid(row=2, column=0, columnspan=2, padx=10, pady=(0, 20))

        # --- Performance Stats ---
        stats_title = customtkinter.CTkLabel(self.results_frame, text="Test Performance", font=customtkinter.CTkFont(size=16, weight="bold"))
        stats_title.grid(row=3, column=0, columnspan=2, padx=10, pady=(10, 5))
        
        # Accuracy
        acc_label = customtkinter.CTkLabel(self.results_frame, text="Accuracy:")
        acc_label.grid(row=4, column=0, padx=10, pady=5, sticky="w")
        self.acc_value = customtkinter.CTkLabel(self.results_frame, text="0.0%", font=customtkinter.CTkFont(weight="bold"))
        self.acc_value.grid(row=4, column=1, padx=10, pady=5, sticky="e")
        
        # Overshoot Tendency
        over_label = customtkinter.CTkLabel(self.results_frame, text="Overshoot Tendency:")
        over_label.grid(row=5, column=0, padx=10, pady=5, sticky="w")
        self.over_value = customtkinter.CTkLabel(self.results_frame, text="0.0%", font=customtkinter.CTkFont(weight="bold"))
        self.over_value.grid(row=5, column=1, padx=10, pady=5, sticky="e")

        # Avg Reaction Time
        react_label = customtkinter.CTkLabel(self.results_frame, text="Avg. Reaction Time:")
        react_label.grid(row=6, column=0, padx=10, pady=5, sticky="w")
        self.react_value = customtkinter.CTkLabel(self.results_frame, text="0 ms", font=customtkinter.CTkFont(weight="bold"))
        self.react_value.grid(row=6, column=1, padx=10, pady=5, sticky="e")
        
        # Targets Timed Out
        timeout_label = customtkinter.CTkLabel(self.results_frame, text="Targets Timed Out:")
        timeout_label.grid(row=7, column=0, padx=10, pady=5, sticky="w")
        self.timeout_value = customtkinter.CTkLabel(self.results_frame, text="0", font=customtkinter.CTkFont(weight="bold"))
        self.timeout_value.grid(row=7, column=1, padx=10, pady=5, sticky="e")
        
        # --- Analysis ---
        self.analysis_label = customtkinter.CTkLabel(self.results_frame, text="Analysis: --", wraplength=400, justify="left")
        self.analysis_label.grid(row=8, column=0, columnspan=2, padx=10, pady=(20, 10), sticky="w")

        # --- Test Again Button ---
        self.test_again_button = customtkinter.CTkButton(self.results_frame, text="Test Again", command=self.show_setup_frame)
        self.test_again_button.grid(row=9, column=0, columnspan=2, padx=10, pady=(10, 10), sticky="ew")

    def run_test(self):
        """Callback function for the 'Start Test' button."""
        try:
            # 1. Get and Validate Inputs
            selected_monitor_str = self.monitor_menu.get()
            selected_monitor_index = self.monitor_names.index(selected_monitor_str)
            selected_monitor = self.monitors[selected_monitor_index]
            
            dpi = int(self.dpi_entry.get())
            baseline_sens = float(self.sens_entry.get())

            if dpi <= 0 or baseline_sens <= 0:
                raise ValueError("Values must be positive.")
            
            self.error_label.configure(text="")

        except (ValueError, IndexError):
            self.error_label.configure(text="Error: Please enter valid, positive numbers for DPI and Sensitivity.")
            return

        # 2. Hide GUI and Run Pygame Test
        self.withdraw()
        test_results = performance_tests.run_tests(selected_monitor, baseline_sens)
        self.deiconify()

        # 3. Calculate Sensitivity
        new_sens, new_edpi = sensitivity_calculator.calculate_new_sensitivity(dpi, test_results, baseline_sens)

        # 4. Display Results
        self.show_results_frame(new_sens, new_edpi, baseline_sens, test_results)

    def show_results_frame(self, new_sens, new_edpi, baseline_sens, test_results):
        """Hides the setup frame and shows the detailed results."""
        self.setup_frame.grid_forget()
        self.results_frame.grid(row=0, column=0, padx=20, pady=20, sticky="nsew")

        # Update recommended sensitivity values
        self.rec_sens_value.configure(text=f"{new_sens:.3f}")
        self.edpi_value.configure(text=f"eDPI: {new_edpi:.0f}")
        
        # Update performance stat values using .get() for safety
        self.acc_value.configure(text=f"{test_results.get('accuracy', 0):.1%}")
        self.over_value.configure(text=f"{test_results.get('overshoot_percentage', 0):.1%}")
        self.react_value.configure(text=f"{test_results.get('average_reaction_time', 0):.0f} ms")
        self.timeout_value.configure(text=f"{test_results.get('targets_timed_out', 0)}")

        # Update analysis text
        if new_sens < baseline_sens:
            analysis_text = "Analysis: Your tendency to overshoot suggests a lower sensitivity would improve your precision."
        elif new_sens > baseline_sens:
            analysis_text = "Analysis: Your tendency to undershoot suggests a slightly higher sensitivity may help you reach targets faster."
        else:
            analysis_text = "Analysis: Your performance was very balanced. The recommended sensitivity is a fine-tuning of the baseline."
        self.analysis_label.configure(text=analysis_text)

    def show_setup_frame(self):
        """Hides the results frame and shows the setup frame."""
        self.results_frame.grid_forget()
        self.setup_frame.grid(row=0, column=0, padx=20, pady=20, sticky="nsew")


if __name__ == "__main__":
    app = App()
    app.mainloop()