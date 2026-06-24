import customtkinter as ctk
import tkintermapview
import random
import threading
import time

# Set initial UI styles
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

class DrvrApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("drvr. - Move Modern")
        self.geometry("1100xr700")
        self.minsize(900, 600)

        # App State Variables
        self.pickup_location = "Current Location (Downtown)"
        self.destination_coords = None
        self.selected_tier = "drvrX"
        self.tier_rates = {
            "drvrX": {"base": 2.50, "per_km": 1.20, "name": "drvrX (Economy)"},
            "drvrComfort": {"base": 4.00, "per_km": 1.80, "name": "drvrComfort (Premium)"},
            "drvrLUXE": {"base": 7.00, "per_km": 3.50, "name": "drvrLUXE (Luxury)"}
        }

        # Configure Grid Layout (Sidebar + Map Area)
        self.grid_columnconfigure(0, weight=0, minsize=360)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.create_sidebar()
        self.create_map_view()

    def create_sidebar(self):
        """Creates the left control panel for booking rides."""
        self.sidebar = ctk.CTkFrame(self, corner_radius=0, fg_color="#1a1a1a")
        self.sidebar.grid(row=0, column=0, sticky="nsew", padx=0, pady=0)
        
        # Logo / Header
        self.logo_label = ctk.CTkLabel(self.sidebar, text="drvr.", font=ctk.CTkFont(family="Helvetica", size=36, weight="bold"), text_color="#3b82f6")
        self.logo_label.pack(padx=30, pady=(40, 10), anchor="w")
        
        self.tagline = ctk.CTkLabel(self.sidebar, text="Where to today?", font=ctk.CTkFont(family="Helvetica", size=16), text_color="#888888")
        self.tagline.pack(padx=30, pady=(0, 30), anchor="w")

        # Input Fields Container
        self.input_frame = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        self.input_frame.pack(padx=30, pady=10, fill="x")

        # Pickup Input (Simulated)
        self.pickup_entry = ctk.CTkEntry(self.input_frame, placeholder_text="Pickup Location", height=45, fg_color="#262626", border_color="#404040")
        self.pickup_entry.insert(0, self.pickup_location)
        self.pickup_entry.configure(state="disabled") # Hardcoded for simulation baseline
        self.pickup_entry.pack(fill="x", pady=(0, 10))

        # Destination Input
        self.dest_entry = ctk.CTkEntry(self.input_frame, placeholder_text="Enter destination city or address", height=45, fg_color="#262626", border_color="#3b82f6")
        self.dest_entry.pack(fill="x", pady=(0, 10))
        self.dest_entry.bind("<Return>", lambda event: self.search_destination())

        # Search Button
        self.search_btn = ctk.CTkButton(self.input_frame, text="Calculate Route", height=40, fg_color="#3b82f6", hover_color="#2563eb", command=self.search_destination)
        self.search_btn.pack(fill="x", pady=(0, 20))

        # Divider
        self.divider = ctk.CTkFrame(self.sidebar, height=2, fg_color="#262626")
        self.divider.pack(fill="x", padx=30, pady=10)

        # Ride Tier Selection
        self.tier_label = ctk.CTkLabel(self.sidebar, text="Select Ride Options:", font=ctk.CTkFont(weight="bold"))
        self.tier_label.pack(padx=30, pady=(10, 5), anchor="w")

        self.tier_var = ctk.StringVar(value="drvrX")
        
        for tier_key, tier_info in self.tier_rates.items():
            rb = ctk.CTkRadioButton(
                self.sidebar, 
                text=tier_info["name"], 
                variable=self.tier_var, 
                value=tier_key,
                command=self.update_fare_estimate,
                fg_color="#3b82f6",
                text_color="#e5e5e5"
            )
            rb.pack(padx=40, pady=8, anchor="w")

        # Fare Display Box
        self.fare_frame = ctk.CTkFrame(self.sidebar, fg_color="#262626", corner_radius=10)
        self.fare_frame.pack(padx=30, pady=20, fill="x")
        
        self.fare_title = ctk.CTkLabel(self.fare_frame, text="Estimated Fare", font=ctk.CTkFont(size=12), text_color="#a3a3a3")
        self.fare_title.pack(pady=(10, 0))
        
        self.fare_amount = ctk.CTkLabel(self.fare_frame, text="$0.00", font=ctk.CTkFont(size=28, weight="bold"))
        self.fare_amount.pack(pady=(0, 10))

        # Action Button
        self.request_btn = ctk.CTkButton(
            self.sidebar, 
            text="Confirm Ride Request", 
            height=50, 
            font=ctk.CTkFont(size=16, weight="bold"),
            fg_color="#10b981", 
            hover_color="#059669",
            state="disabled",
            command=self.process_ride_request
        )
        self.request_btn.pack(padx=30, pady=(10, 20), fill="x", side="bottom")

    def create_map_view(self):
        """Initializes the map view widget."""
        self.map_frame = ctk.CTkFrame(self)
        self.map_frame.grid(row=0, column=1, sticky="nsew", padx=0, pady=0)
        
        # Setup the interactive map widget
        self.map_widget = tkintermapview.TkinterMapView(self.map_frame, corner_radius=0)
        self.map_widget.pack(fill="both", expand=True)
        
        # Set default view to a metropolitan area (e.g., New York City)
        self.map_widget.set_position(40.7128, -74.0060) 
        self.map_widget.set_zoom(12)
        
        # Place a mock marker for current location
        self.map_widget.set_marker(40.7128, -74.0060, text="Your Location")

    def search_destination(self):
        """Geocodes user input and updates the map view and pricing."""
        target_address = self.dest_entry.get()
        if not target_address:
            return

        # Use the open-source geocoding service built into the widget
        location = self.map_widget.set_address(target_address, marker=True)
        
        if location:
            self.destination_coords = location.coords
            self.map_widget.set_zoom(14)
            self.update_fare_estimate()
            self.request_btn.configure(state="normal")
        else:
            self.fare_amount.configure(text="Location Not Found", font=ctk.CTkFont(size=16, weight="bold"))
            self.request_btn.configure(state="disabled")

    def update_fare_estimate(self):
        """Calculates a pseudo-randomized realistic distance fare based on selected tier."""
        if not self.destination_coords:
            return
            
        # Simulate a distance calculation (using static bounds for demonstration)
        random.seed(len(self.dest_entry.get())) 
        simulated_distance_km = random.uniform(3.5, 25.0)
        
        tier = self.tier_var.get()
        rates = self.tier_rates[tier]
        
        total_fare = rates["base"] + (simulated_distance_km * rates["per_km"])
        self.fare_amount.configure(text=f"${total_fare:.2f}", font=ctk.CTkFont(size=28, weight="bold"))

    def process_ride_request(self):
        """Spawns an asynchronous thread to handle driver matching animation."""
        self.request_btn.configure(state="disabled", text="Connecting to Drivers...", fg_color="#d97706")
        # Run in thread to keep GUI responsive
        threading.Thread(target=self.simulate_driver_match, daemon=True).start()

    def simulate_driver_match(self):
        """Simulates finding a driver and updates UI upon completion."""
        time.sleep(3.5) # Fake network delay
        
        # Generate fake driver data
        drivers = ["Alex (Tesla Model 3)", "Sarah (Toyota Camry)", "Michael (BMW 5 Series)", "Emily (Ford Mustang Mach-E)"]
        selected_driver = random.choice(drivers)
        arrival_time = random.randint(2, 7)

        # Update UI components safely back on main thread
        self.after(0, lambda: self.show_match_success(selected_driver, arrival_time))

    def show_match_success(self, driver_details, minutes):
        """Displays driver allocation information to user."""
        self.request_btn.configure(text="Driver Dispatched!", fg_color="#2563eb")
        
        # Show a popup notification window
        success_pop = ctk.CTkToplevel(self)
        success_pop.title("Match Found!")
        success_pop.geometry("400x200")
        success_pop.resizable(False, False)
        success_pop.attributes("-topmost", True)
        
        lbl_title = ctk.CTkLabel(success_pop, text="Ride Confirmed! 🎉", font=ctk.CTkFont(size=20, weight="bold"), text_color="#10b981")
        lbl_title.pack(pady=(25, 10))
        
        lbl_driver = ctk.CTkLabel(success_pop, text=f"Driver: {driver_details}", font=ctk.CTkFont(size=14))
        lbl_driver.pack(pady=5)
        
        lbl_time = ctk.CTkLabel(success_pop, text=f"Arriving in {minutes} minutes.", font=ctk.CTkFont(size=14, weight="bold"))
        lbl_time.pack(pady=5)
        
        btn_close = ctk.CTkButton(success_pop, text="Awesome", width=120, command=success_pop.destroy)
        btn_close.pack(pady=(15, 10))


if __name__ == "__main__":
    app = DrvrApp()
    app.mainloop()