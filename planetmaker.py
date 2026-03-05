#!/usr/bin/env python3
"""
INFINITE UNIVERSE GENERATOR - Every Click = New Random World
Unlimited procedural planets with unique textures, colors, and characteristics
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from PIL import Image, ImageDraw, ImageTk, ImageFilter
import random
import math
import time
import colorsys
import os
import hashlib

class InfiniteUniverseGenerator:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("🌌 INFINITE UNIVERSE - Every Click = New World")
        self.window.geometry("1300x900")
        self.window.configure(bg='#030303')
        
        # Stats
        self.generation_count = 0
        self.current_image = None
        self.current_seed = 0
        self.current_world_data = {}
        
        # World type probabilities (all random)
        self.world_types = [
            "rocky", "lava", "ocean", "ice", "gas", "forest", 
            "desert", "alien", "crystal", "void", "jungle", "volcanic",
            "tundra", "swamp", "metal", "ringed", "binary", "molten",
            "frozen", "toxic", "radiant", "shadow", "prism", "chaos"
        ]
        
        self.setup_gui()
        self.generate_world()  # First world
    
    def setup_gui(self):
        # Main container
        main_frame = tk.Frame(self.window, bg='#030303')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Top bar - Stats
        top_bar = tk.Frame(main_frame, bg='#111111', height=70)
        top_bar.pack(fill=tk.X, pady=(0, 20))
        top_bar.pack_propagate(False)
        
        # Title with counter
        title_frame = tk.Frame(top_bar, bg='#111111')
        title_frame.pack(side=tk.LEFT, padx=20)
        
        tk.Label(title_frame, text="🌌 INFINITE UNIVERSE", 
                bg='#111111', fg='#00ffff',
                font=('Arial', 20, 'bold')).pack(side=tk.LEFT)
        
        self.counter_label = tk.Label(title_frame, 
                                     text="[WORLD #000000]",
                                     bg='#111111', fg='#ffff00',
                                     font=('Courier', 16, 'bold'))
        self.counter_label.pack(side=tk.LEFT, padx=20)
        
        # Generate button (BIG RED)
        self.generate_btn = tk.Button(top_bar, 
                                     text="🌍 GENERATE NEW WORLD 🌍",
                                     command=self.generate_world,
                                     bg='#ff3300', fg='white',
                                     font=('Arial', 16, 'bold'),
                                     height=2, width=25,
                                     relief=tk.RAISED, bd=4)
        self.generate_btn.pack(side=tk.RIGHT, padx=20)
        
        # Main content area
        content_frame = tk.Frame(main_frame, bg='#030303')
        content_frame.pack(fill=tk.BOTH, expand=True)
        
        # Left panel - World Info
        left_panel = tk.Frame(content_frame, bg='#111111', width=350)
        left_panel.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 20))
        left_panel.pack_propagate(False)
        
        # World Preview (small)
        preview_frame = tk.LabelFrame(left_panel, text="🌠 CURRENT WORLD", 
                                     bg='#111111', fg='#00ffff',
                                     font=('Arial', 12, 'bold'))
        preview_frame.pack(pady=15, padx=10, fill=tk.X)
        
        self.preview_canvas = tk.Canvas(preview_frame, bg='#000000',
                                       width=300, height=300,
                                       highlightthickness=2,
                                       highlightbackground='#333333')
        self.preview_canvas.pack(pady=10, padx=10)
        
        # World Classification
        class_frame = tk.LabelFrame(left_panel, text="📊 WORLD CLASSIFICATION", 
                                   bg='#111111', fg='#00ffff',
                                   font=('Arial', 12, 'bold'))
        class_frame.pack(pady=15, padx=10, fill=tk.X)
        
        self.class_text = tk.Text(class_frame, bg='#1a1a1a', fg='#ffffff',
                                 font=('Courier', 10), height=4,
                                 wrap=tk.WORD)
        self.class_text.pack(padx=10, pady=10, fill=tk.X)
        
        # Detailed Stats
        stats_frame = tk.LabelFrame(left_panel, text="📡 PLANETARY DATA", 
                                   bg='#111111', fg='#00ffff',
                                   font=('Arial', 12, 'bold'))
        stats_frame.pack(pady=15, padx=10, fill=tk.BOTH, expand=True)
        
        self.stats_text = tk.Text(stats_frame, bg='#1a1a1a', fg='#00ff00',
                                 font=('Courier', 10), height=15,
                                 wrap=tk.WORD)
        self.stats_text.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
        
        # Save button
        self.save_btn = tk.Button(left_panel, text="💾 SAVE THIS WORLD",
                                 command=self.save_image,
                                 bg='#44aa44', fg='white',
                                 font=('Arial', 14, 'bold'),
                                 height=2)
        self.save_btn.pack(pady=10, padx=10, fill=tk.X)
        
        # Right panel - Main Canvas
        canvas_frame = tk.Frame(content_frame, bg='#111111')
        canvas_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        self.canvas = tk.Canvas(canvas_frame, bg='#000000',
                              highlightthickness=3,
                              highlightbackground='#333333')
        self.canvas.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        self.canvas.bind('<Configure>', self.on_resize)
    
    def generate_world(self):
        """Generate a completely random new world"""
        try:
            self.generation_count += 1
            
            # Generate random seed from time + counter (ensures uniqueness)
            seed_base = int(time.time() * 1000) ^ (self.generation_count * random.randint(1, 9999))
            self.current_seed = abs(seed_base) % 9999999
            random.seed(self.current_seed)
            
            # Pick random world type
            world_type = random.choice(self.world_types)
            
            # Random size (always high res)
            width = random.choice([1024, 1280, 1440, 1600, 1920])
            height = random.choice([1024, 1280, 1440, 1600, 1080])
            
            start_time = time.time()
            
            # Generate the world based on type
            if world_type == "rocky":
                img, world_data = self.generate_rocky_world(width, height)
            elif world_type == "lava":
                img, world_data = self.generate_lava_world(width, height)
            elif world_type == "ocean":
                img, world_data = self.generate_ocean_world(width, height)
            elif world_type == "ice":
                img, world_data = self.generate_ice_world(width, height)
            elif world_type == "gas":
                img, world_data = self.generate_gas_world(width, height)
            elif world_type == "forest":
                img, world_data = self.generate_forest_world(width, height)
            elif world_type == "desert":
                img, world_data = self.generate_desert_world(width, height)
            elif world_type == "alien":
                img, world_data = self.generate_alien_world(width, height)
            elif world_type == "crystal":
                img, world_data = self.generate_crystal_world(width, height)
            elif world_type == "void":
                img, world_data = self.generate_void_world(width, height)
            elif world_type == "jungle":
                img, world_data = self.generate_jungle_world(width, height)
            elif world_type == "volcanic":
                img, world_data = self.generate_volcanic_world(width, height)
            elif world_type == "tundra":
                img, world_data = self.generate_tundra_world(width, height)
            elif world_type == "swamp":
                img, world_data = self.generate_swamp_world(width, height)
            elif world_type == "metal":
                img, world_data = self.generate_metal_world(width, height)
            elif world_type == "ringed":
                img, world_data = self.generate_ringed_world(width, height)
            elif world_type == "binary":
                img, world_data = self.generate_binary_world(width, height)
            elif world_type == "molten":
                img, world_data = self.generate_molten_world(width, height)
            elif world_type == "frozen":
                img, world_data = self.generate_frozen_world(width, height)
            elif world_type == "toxic":
                img, world_data = self.generate_toxic_world(width, height)
            elif world_type == "radiant":
                img, world_data = self.generate_radiant_world(width, height)
            elif world_type == "shadow":
                img, world_data = self.generate_shadow_world(width, height)
            elif world_type == "prism":
                img, world_data = self.generate_prism_world(width, height)
            else:  # chaos
                img, world_data = self.generate_chaos_world(width, height)
            
            # Add random atmospheric effects
            if random.random() > 0.7:
                img = self.add_atmosphere(img)
            
            # Add random rings sometimes
            if random.random() > 0.8 and world_type not in ["ringed", "binary"]:
                img = self.add_rings(img)
            
            # Add background stars
            img = self.add_stars(img)
            
            self.current_image = img
            self.current_world_data = world_data
            
            # Update counter
            self.counter_label.config(text=f"[WORLD #{self.generation_count:06d}]")
            
            # Display
            self.display_image(img)
            self.display_preview(img)
            self.update_info(world_data, start_time)
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to generate world: {str(e)}")
    
    def generate_rocky_world(self, width, height):
        """Earth-like rocky planet with random colors"""
        img = Image.new('RGB', (width, height), 'black')
        pixels = img.load()
        
        center_x, center_y = width//2, height//2
        radius = min(width, height) // 2 - random.randint(40, 80)
        
        # Random color scheme
        land_hue = random.uniform(0.2, 0.5)  # Greens to browns
        water_hue = random.uniform(0.5, 0.7)  # Blues
        
        land_color = colorsys.hsv_to_rgb(land_hue, 0.8, 1.0)
        water_color = colorsys.hsv_to_rgb(water_hue, 0.9, 1.0)
        
        # Generate terrain
        for x in range(width):
            for y in range(height):
                dx = x - center_x
                dy = y - center_y
                dist = math.sqrt(dx*dx + dy*dy)
                
                if dist < radius:
                    # Terrain noise
                    noise1 = math.sin(dist * 0.05) * math.cos(dx * 0.01) * math.sin(dy * 0.01)
                    noise2 = math.cos(dist * 0.04 + dx * 0.02) * math.sin(dy * 0.02)
                    terrain = (noise1 + noise2 + 2) / 4
                    
                    # Land or water based on terrain
                    if terrain > 0.5:
                        r = int(land_color[0] * 255 * terrain)
                        g = int(land_color[1] * 255 * terrain)
                        b = int(land_color[2] * 255 * terrain)
                    else:
                        r = int(water_color[0] * 255 * (1 - terrain))
                        g = int(water_color[1] * 255 * (1 - terrain))
                        b = int(water_color[2] * 255)
                    
                    pixels[x, y] = (r, g, b)
        
        # Generate world data
        world_data = {
            'type': 'Rocky Planet',
            'name': self.generate_planet_name(),
            'atmosphere': random.choice(['Nitrogen-Oxygen', 'Carbon Dioxide', 'Thin', 'None']),
            'gravity': round(random.uniform(0.7, 1.3), 2),
            'temperature': random.randint(20, 80),
            'water': random.randint(30, 70),
            'life': random.choice(['Microbial', 'None', 'Primitive']),
            'color': f'RGB({int(land_color[0]*255)},{int(land_color[1]*255)},{int(land_color[2]*255)})'
        }
        
        return img, world_data
    
    def generate_lava_world(self, width, height):
        """Molten lava planet with flowing patterns"""
        img = Image.new('RGB', (width, height), 'black')
        pixels = img.load()
        
        center_x, center_y = width//2, height//2
        radius = min(width, height) // 2 - random.randint(40, 80)
        
        # Random lava colors
        r_base = random.randint(200, 255)
        g_base = random.randint(50, 150)
        b_base = random.randint(0, 50)
        
        for x in range(width):
            for y in range(height):
                dx = x - center_x
                dy = y - center_y
                dist = math.sqrt(dx*dx + dy*dy)
                
                if dist < radius:
                    # Flow patterns
                    flow = math.sin(dist * 0.1 + x * 0.02) * math.cos(dist * 0.1 + y * 0.02)
                    heat = (flow + 1) / 2
                    
                    r = r_base
                    g = int(g_base * heat)
                    b = int(b_base * heat * heat)
                    
                    pixels[x, y] = (r, g, b)
        
        world_data = {
            'type': 'Lava World',
            'name': self.generate_planet_name(),
            'atmosphere': random.choice(['Sulfur Dioxide', 'Carbon Dioxide', 'Volcanic']),
            'gravity': round(random.uniform(0.8, 1.4), 2),
            'temperature': random.randint(800, 1500),
            'water': 0,
            'life': 'None',
            'color': f'RGB({r_base},{g_base},{b_base})'
        }
        
        return img, world_data
    
    def generate_ocean_world(self, width, height):
        """Water world with wave patterns"""
        img = Image.new('RGB', (width, height), 'black')
        pixels = img.load()
        
        center_x, center_y = width//2, height//2
        radius = min(width, height) // 2 - random.randint(40, 80)
        
        # Random ocean colors
        blue_hue = random.uniform(0.55, 0.7)
        blue_color = colorsys.hsv_to_rgb(blue_hue, 0.9, 1.0)
        
        for x in range(width):
            for y in range(height):
                dx = x - center_x
                dy = y - center_y
                dist = math.sqrt(dx*dx + dy*dy)
                
                if dist < radius:
                    # Wave patterns
                    wave1 = math.sin(dist * 0.15 + x * 0.02)
                    wave2 = math.cos(dist * 0.12 + y * 0.02)
                    depth = (wave1 + wave2 + 2) / 4
                    
                    r = int(blue_color[0] * 255 * depth)
                    g = int(blue_color[1] * 255 * depth)
                    b = int(blue_color[2] * 255)
                    
                    pixels[x, y] = (r, g, b)
        
        world_data = {
            'type': 'Ocean World',
            'name': self.generate_planet_name(),
            'atmosphere': random.choice(['Nitrogen-Oxygen', 'Water Vapor', 'Thick']),
            'gravity': round(random.uniform(0.9, 1.2), 2),
            'temperature': random.randint(10, 40),
            'water': 100,
            'life': random.choice(['Aquatic', 'Microbial', 'None']),
            'color': f'RGB({int(blue_color[0]*255)},{int(blue_color[1]*255)},{int(blue_color[2]*255)})'
        }
        
        return img, world_data
    
    def generate_ice_world(self, width, height):
        """Frozen ice planet"""
        img = Image.new('RGB', (width, height), 'black')
        pixels = img.load()
        
        center_x, center_y = width//2, height//2
        radius = min(width, height) // 2 - random.randint(40, 80)
        
        for x in range(width):
            for y in range(height):
                dx = x - center_x
                dy = y - center_y
                dist = math.sqrt(dx*dx + dy*dy)
                
                if dist < radius:
                    # Ice crystals
                    crystal = math.sin(dist * 0.2 + x * 0.03) * math.cos(dist * 0.2 + y * 0.03)
                    brightness = int(150 + 105 * crystal)
                    
                    # Ice colors (blue-white)
                    r = brightness
                    g = brightness
                    b = random.randint(230, 255)
                    
                    pixels[x, y] = (r, g, b)
        
        world_data = {
            'type': 'Ice World',
            'name': self.generate_planet_name(),
            'atmosphere': random.choice(['Thin', 'Methane', 'None']),
            'gravity': round(random.uniform(0.6, 1.1), 2),
            'temperature': random.randint(-100, -20),
            'water': 100,
            'life': 'None',
            'color': 'Blue-White'
        }
        
        return img, world_data
    
    def generate_gas_world(self, width, height):
        """Gas giant with bands"""
        img = Image.new('RGB', (width, height), 'black')
        pixels = img.load()
        
        center_x, center_y = width//2, height//2
        radius = min(width, height) // 2 - random.randint(40, 80)
        
        # Random band colors
        base_hue = random.random()
        band_count = random.randint(3, 8)
        
        for x in range(width):
            for y in range(height):
                dx = x - center_x
                dy = y - center_y
                dist = math.sqrt(dx*dx + dy*dy)
                
                if dist < radius:
                    # Banded pattern
                    band = math.sin(dy * 0.02 + dist * 0.01) * band_count
                    band_index = int((band + 1) / 2 * band_count) % band_count
                    
                    # Color variation by band
                    hue = (base_hue + band_index * 0.1) % 1.0
                    rgb = colorsys.hsv_to_rgb(hue, 0.8, 1.0)
                    
                    r = int(rgb[0] * 255)
                    g = int(rgb[1] * 255)
                    b = int(rgb[2] * 255)
                    
                    pixels[x, y] = (r, g, b)
        
        world_data = {
            'type': 'Gas Giant',
            'name': self.generate_planet_name(),
            'atmosphere': 'Hydrogen-Helium',
            'gravity': round(random.uniform(1.5, 2.5), 2),
            'temperature': random.randint(-150, -50),
            'water': 0,
            'life': 'None',
            'bands': band_count
        }
        
        return img, world_data
    
    def generate_forest_world(self, width, height):
        """Lush forest planet"""
        img = Image.new('RGB', (width, height), 'black')
        pixels = img.load()
        
        center_x, center_y = width//2, height//2
        radius = min(width, height) // 2 - random.randint(40, 80)
        
        # Random green hues
        green_hue = random.uniform(0.25, 0.4)
        
        for x in range(width):
            for y in range(height):
                dx = x - center_x
                dy = y - center_y
                dist = math.sqrt(dx*dx + dy*dy)
                
                if dist < radius:
                    # Vegetation patterns
                    veg = math.sin(dist * 0.1 + x * 0.02) * math.cos(dist * 0.1 + y * 0.02)
                    veg = (veg + 1) / 2
                    
                    # Forest greens
                    r = int(50 + 100 * veg)
                    g = int(100 + 155 * veg)
                    b = int(50 + 50 * veg)
                    
                    pixels[x, y] = (r, g, b)
        
        world_data = {
            'type': 'Forest World',
            'name': self.generate_planet_name(),
            'atmosphere': 'Nitrogen-Oxygen',
            'gravity': round(random.uniform(0.8, 1.2), 2),
            'temperature': random.randint(15, 35),
            'water': random.randint(40, 80),
            'life': random.choice(['Diverse', 'Abundant', 'Complex']),
            'color': 'Green'
        }
        
        return img, world_data
    
    def generate_desert_world(self, width, height):
        """Arid desert planet"""
        img = Image.new('RGB', (width, height), 'black')
        pixels = img.load()
        
        center_x, center_y = width//2, height//2
        radius = min(width, height) // 2 - random.randint(40, 80)
        
        # Random desert colors
        desert_hue = random.uniform(0.05, 0.15)  # Oranges/browns
        
        for x in range(width):
            for y in range(height):
                dx = x - center_x
                dy = y - center_y
                dist = math.sqrt(dx*dx + dy*dy)
                
                if dist < radius:
                    # Dune patterns
                    dune = math.sin(dist * 0.12 + x * 0.03) * math.cos(dist * 0.12 + y * 0.03)
                    dune = (dune + 1) / 2
                    
                    rgb = colorsys.hsv_to_rgb(desert_hue, 0.8, dune)
                    r = int(rgb[0] * 255)
                    g = int(rgb[1] * 255)
                    b = int(rgb[2] * 255)
                    
                    pixels[x, y] = (r, g, b)
        
        world_data = {
            'type': 'Desert World',
            'name': self.generate_planet_name(),
            'atmosphere': random.choice(['Thin', 'Carbon Dioxide', 'Dusty']),
            'gravity': round(random.uniform(0.7, 1.1), 2),
            'temperature': random.randint(40, 80),
            'water': random.randint(0, 10),
            'life': random.choice(['None', 'Microbial']),
            'color': f'Orange'
        }
        
        return img, world_data
    
    def generate_alien_world(self, width, height):
        """Exotic alien planet with strange colors"""
        img = Image.new('RGB', (width, height), 'black')
        pixels = img.load()
        
        center_x, center_y = width//2, height//2
        radius = min(width, height) // 2 - random.randint(40, 80)
        
        # Random alien colors (unusual combinations)
        hue1 = random.random()
        hue2 = (hue1 + random.uniform(0.3, 0.7)) % 1.0
        
        for x in range(width):
            for y in range(height):
                dx = x - center_x
                dy = y - center_y
                dist = math.sqrt(dx*dx + dy*dy)
                
                if dist < radius:
                    # Alien patterns
                    pattern = math.sin(dist * 0.15 + x * 0.04) * math.cos(dist * 0.15 + y * 0.04)
                    pattern = (pattern + 1) / 2
                    
                    # Blend two alien colors
                    if pattern > 0.5:
                        rgb = colorsys.hsv_to_rgb(hue1, 0.9, pattern)
                    else:
                        rgb = colorsys.hsv_to_rgb(hue2, 0.9, 1 - pattern)
                    
                    r = int(rgb[0] * 255)
                    g = int(rgb[1] * 255)
                    b = int(rgb[2] * 255)
                    
                    pixels[x, y] = (r, g, b)
        
        world_data = {
            'type': 'Alien World',
            'name': self.generate_alien_name(),
            'atmosphere': random.choice(['Exotic', 'Methane', 'Ammonia', 'Unknown']),
            'gravity': round(random.uniform(0.5, 2.0), 2),
            'temperature': random.randint(-50, 200),
            'water': random.randint(0, 100),
            'life': random.choice(['Unknown', 'Strange', 'None']),
            'color': 'Unearthly'
        }
        
        return img, world_data
    
    def generate_crystal_world(self, width, height):
        """Crystalline planet"""
        img = Image.new('RGB', (width, height), 'black')
        pixels = img.load()
        
        center_x, center_y = width//2, height//2
        radius = min(width, height) // 2 - random.randint(40, 80)
        
        for x in range(width):
            for y in range(height):
                dx = x - center_x
                dy = y - center_y
                dist = math.sqrt(dx*dx + dy*dy)
                
                if dist < radius:
                    # Crystal patterns
                    crystal = math.sin(dist * 0.2 + x * 0.05) * math.cos(dist * 0.2 + y * 0.05)
                    crystal = abs(crystal)
                    
                    # Prismatic colors
                    hue = (dist * 0.01 + crystal) % 1.0
                    rgb = colorsys.hsv_to_rgb(hue, 1.0, crystal)
                    
                    r = int(rgb[0] * 255)
                    g = int(rgb[1] * 255)
                    b = int(rgb[2] * 255)
                    
                    pixels[x, y] = (r, g, b)
        
        world_data = {
            'type': 'Crystal World',
            'name': self.generate_planet_name(),
            'atmosphere': random.choice(['Thin', 'None']),
            'gravity': round(random.uniform(0.6, 1.0), 2),
            'temperature': random.randint(-50, 30),
            'water': 0,
            'life': 'None',
            'color': 'Prismatic'
        }
        
        return img, world_data
    
    def generate_void_world(self, width, height):
        """Dark, void-like planet"""
        img = Image.new('RGB', (width, height), 'black')
        pixels = img.load()
        
        center_x, center_y = width//2, height//2
        radius = min(width, height) // 2 - random.randint(40, 80)
        
        for x in range(width):
            for y in range(height):
                dx = x - center_x
                dy = y - center_y
                dist = math.sqrt(dx*dx + dy*dy)
                
                if dist < radius:
                    # Void patterns (dark with faint glow)
                    void = math.sin(dist * 0.1) * math.cos(x * 0.01) * math.sin(y * 0.01)
                    brightness = int(50 + 50 * void)
                    
                    # Dark purples/blacks
                    r = int(brightness * 0.7)
                    g = int(brightness * 0.5)
                    b = brightness
                    
                    pixels[x, y] = (r, g, b)
        
        world_data = {
            'type': 'Void World',
            'name': self.generate_dark_name(),
            'atmosphere': 'None',
            'gravity': round(random.uniform(0.3, 0.7), 2),
            'temperature': random.randint(-200, -100),
            'water': 0,
            'life': 'None',
            'color': 'Dark'
        }
        
        return img, world_data
    
    def generate_jungle_world(self, width, height):
        """Dense jungle planet"""
        img = Image.new('RGB', (width, height), 'black')
        pixels = img.load()
        
        center_x, center_y = width//2, height//2
        radius = min(width, height) // 2 - random.randint(40, 80)
        
        for x in range(width):
            for y in range(height):
                dx = x - center_x
                dy = y - center_y
                dist = math.sqrt(dx*dx + dy*dy)
                
                if dist < radius:
                    # Dense vegetation patterns
                    veg = math.sin(dist * 0.15 + x * 0.03) * math.cos(dist * 0.15 + y * 0.03)
                    veg = (veg + 1) / 2
                    
                    # Deep jungle greens
                    r = int(30 + 70 * veg)
                    g = int(80 + 175 * veg)
                    b = int(30 + 50 * veg)
                    
                    pixels[x, y] = (r, g, b)
        
        world_data = {
            'type': 'Jungle World',
            'name': self.generate_planet_name(),
            'atmosphere': 'Dense Nitrogen-Oxygen',
            'gravity': round(random.uniform(0.9, 1.3), 2),
            'temperature': random.randint(25, 45),
            'water': random.randint(60, 90),
            'life': 'Abundant',
            'color': 'Deep Green'
        }
        
        return img, world_data
    
    def generate_volcanic_world(self, width, height):
        """Active volcanic planet"""
        img = Image.new('RGB', (width, height), 'black')
        pixels = img.load()
        
        center_x, center_y = width//2, height//2
        radius = min(width, height) // 2 - random.randint(40, 80)
        
        for x in range(width):
            for y in range(height):
                dx = x - center_x
                dy = y - center_y
                dist = math.sqrt(dx*dx + dy*dy)
                
                if dist < radius:
                    # Volcanic patterns
                    volcano = math.sin(dist * 0.12 + x * 0.04) * math.cos(dist * 0.12 + y * 0.04)
                    heat = (volcano + 1) / 2
                    
                    # Mix of black rock and lava
                    if heat > 0.7:
                        # Lava
                        r = 255
                        g = int(200 * heat)
                        b = int(100 * heat)
                    else:
                        # Black rock
                        r = int(50 + 50 * heat)
                        g = int(30 + 30 * heat)
                        b = int(30 + 30 * heat)
                    
                    pixels[x, y] = (r, g, b)
        
        world_data = {
            'type': 'Volcanic World',
            'name': self.generate_planet_name(),
            'atmosphere': 'Sulfur Dioxide',
            'gravity': round(random.uniform(0.8, 1.3), 2),
            'temperature': random.randint(300, 800),
            'water': 0,
            'life': 'None',
            'color': 'Black/Red'
        }
        
        return img, world_data
    
    def generate_tundra_world(self, width, height):
        """Cold tundra planet"""
        img = Image.new('RGB', (width, height), 'black')
        pixels = img.load()
        
        center_x, center_y = width//2, height//2
        radius = min(width, height) // 2 - random.randint(40, 80)
        
        for x in range(width):
            for y in range(height):
                dx = x - center_x
                dy = y - center_y
                dist = math.sqrt(dx*dx + dy*dy)
                
                if dist < radius:
                    # Tundra patterns
                    tundra = math.sin(dist * 0.1 + x * 0.02) * math.cos(dist * 0.1 + y * 0.02)
                    tundra = (tundra + 1) / 2
                    
                    # Cold grays and whites
                    base = int(150 + 105 * tundra)
                    r = base
                    g = base
                    b = int(base + 50 * tundra)
                    
                    pixels[x, y] = (r, g, b)
        
        world_data = {
            'type': 'Tundra World',
            'name': self.generate_cold_name(),
            'atmosphere': random.choice(['Thin', 'Nitrogen']),
            'gravity': round(random.uniform(0.7, 1.1), 2),
            'temperature': random.randint(-60, -10),
            'water': random.randint(20, 40),
            'life': random.choice(['None', 'Hardy']),
            'color': 'White/Gray'
        }
        
        return img, world_data
    
    def generate_swamp_world(self, width, height):
        """Murky swamp planet"""
        img = Image.new('RGB', (width, height), 'black')
        pixels = img.load()
        
        center_x, center_y = width//2, height//2
        radius = min(width, height) // 2 - random.randint(40, 80)
        
        for x in range(width):
            for y in range(height):
                dx = x - center_x
                dy = y - center_y
                dist = math.sqrt(dx*dx + dy*dy)
                
                if dist < radius:
                    # Swamp patterns
                    swamp = math.sin(dist * 0.1 + x * 0.02) * math.cos(dist * 0.1 + y * 0.02)
                    swamp = (swamp + 1) / 2
                    
                    # Murky greens/browns
                    r = int(80 + 100 * swamp)
                    g = int(100 + 100 * swamp)
                    b = int(50 + 30 * swamp)
                    
                    pixels[x, y] = (r, g, b)
        
        world_data = {
            'type': 'Swamp World',
            'name': self.generate_planet_name(),
            'atmosphere': 'Damp Nitrogen',
            'gravity': round(random.uniform(0.8, 1.2), 2),
            'temperature': random.randint(20, 40),
            'water': random.randint(70, 95),
            'life': random.choice(['Primitive', 'Diverse']),
            'color': 'Murky Green'
        }
        
        return img, world_data
    
    def generate_metal_world(self, width, height):
        """Metallic/industrial planet"""
        img = Image.new('RGB', (width, height), 'black')
        pixels = img.load()
        
        center_x, center_y = width//2, height//2
        radius = min(width, height) // 2 - random.randint(40, 80)
        
        for x in range(width):
            for y in range(height):
                dx = x - center_x
                dy = y - center_y
                dist = math.sqrt(dx*dx + dy*dy)
                
                if dist < radius:
                    # Metallic patterns
                    metal = math.sin(dist * 0.15 + x * 0.03) * math.cos(dist * 0.15 + y * 0.03)
                    shine = (metal + 1) / 2
                    
                    # Metallic colors
                    r = int(180 + 75 * shine)
                    g = int(180 + 75 * shine)
                    b = int(200 + 55 * shine)
                    
                    pixels[x, y] = (r, g, b)
        
        world_data = {
            'type': 'Metal World',
            'name': self.generate_industrial_name(),
            'atmosphere': random.choice(['Thin', 'None', 'Toxic']),
            'gravity': round(random.uniform(1.2, 2.0), 2),
            'temperature': random.randint(-50, 50),
            'water': 0,
            'life': 'None',
            'color': 'Silver'
        }
        
        return img, world_data
    
    def generate_ringed_world(self, width, height):
        """Planet with rings"""
        img = Image.new('RGB', (width, height), 'black')
        draw = ImageDraw.Draw(img)
        
        center_x, center_y = width//2, height//2
        radius = min(width, height) // 3
        
        # Generate planet first
        planet_img, planet_data = self.generate_rocky_world(width, height)
        img.paste(planet_img, (0, 0))
        
        # Add rings
        ring_color = (random.randint(150, 255), 
                     random.randint(150, 255), 
                     random.randint(150, 255))
        
        for i in range(radius + 20, radius + 80, 5):
            # Draw elliptical rings
            draw.ellipse([center_x - i, center_y - i//2,
                         center_x + i, center_y + i//2],
                        outline=ring_color, width=2)
        
        world_data = planet_data
        world_data['type'] = 'Ringed Planet'
        world_data['rings'] = True
        
        return img, world_data
    
    def generate_binary_world(self, width, height):
        """Binary planet system"""
        img = Image.new('RGB', (width, height), 'black')
        
        center_x, center_y = width//2, height//2
        
        # Generate two planets
        planet1_img, data1 = self.generate_rocky_world(width//2, height//2)
        planet2_img, data2 = self.generate_rocky_world(width//2, height//2)
        
        # Resize
        planet1_img = planet1_img.resize((width//2, height//2))
        planet2_img = planet2_img.resize((width//2, height//2))
        
        # Paste them orbiting
        img.paste(planet1_img, (center_x - width//2 - 50, center_y - height//4))
        img.paste(planet2_img, (center_x + 50, center_y - height//4))
        
        world_data = {
            'type': 'Binary System',
            'name': f"{data1['name']}-{data2['name']}",
            'atmosphere': 'Shared',
            'gravity': 'Complex',
            'temperature': random.randint(-50, 100),
            'water': random.randint(0, 100),
            'life': random.choice(['None', 'Possible']),
            'worlds': 2
        }
        
        return img, world_data
    
    def generate_molten_world(self, width, height):
        """Partially molten planet"""
        img = Image.new('RGB', (width, height), 'black')
        pixels = img.load()
        
        center_x, center_y = width//2, height//2
        radius = min(width, height) // 2 - random.randint(40, 80)
        
        for x in range(width):
            for y in range(height):
                dx = x - center_x
                dy = y - center_y
                dist = math.sqrt(dx*dx + dy*dy)
                
                if dist < radius:
                    # Molten patterns
                    molten = math.sin(dist * 0.08 + x * 0.03) * math.cos(dist * 0.08 + y * 0.03)
                    heat = (molten + 1) / 2
                    
                    # Mix of solid and molten
                    if heat > 0.6:
                        r = 255
                        g = int(200 * heat)
                        b = int(50 * heat)
                    else:
                        r = int(100 + 50 * heat)
                        g = int(60 + 40 * heat)
                        b = int(40 + 30 * heat)
                    
                    pixels[x, y] = (r, g, b)
        
        world_data = {
            'type': 'Molten World',
            'name': self.generate_planet_name(),
            'atmosphere': 'Volcanic',
            'gravity': round(random.uniform(0.9, 1.4), 2),
            'temperature': random.randint(400, 900),
            'water': 0,
            'life': 'None',
            'color': 'Orange/Black'
        }
        
        return img, world_data
    
    def generate_frozen_world(self, width, height):
        """Deep frozen planet"""
        img = Image.new('RGB', (width, height), 'black')
        pixels = img.load()
        
        center_x, center_y = width//2, height//2
        radius = min(width, height) // 2 - random.randint(40, 80)
        
        for x in range(width):
            for y in range(height):
                dx = x - center_x
                dy = y - center_y
                dist = math.sqrt(dx*dx + dy*dy)
                
                if dist < radius:
                    # Ice patterns
                    ice = math.sin(dist * 0.18 + x * 0.04) * math.cos(dist * 0.18 + y * 0.04)
                    brightness = int(180 + 75 * ice)
                    
                    # Cold blues
                    r = brightness
                    g = brightness
                    b = 255
                    
                    pixels[x, y] = (r, g, b)
        
        world_data = {
            'type': 'Frozen World',
            'name': self.generate_cold_name(),
            'atmosphere': random.choice(['None', 'Methane']),
            'gravity': round(random.uniform(0.5, 0.9), 2),
            'temperature': random.randint(-200, -80),
            'water': 100,
            'life': 'None',
            'color': 'Ice Blue'
        }
        
        return img, world_data
    
    def generate_toxic_world(self, width, height):
        """Toxic/poison planet"""
        img = Image.new('RGB', (width, height), 'black')
        pixels = img.load()
        
        center_x, center_y = width//2, height//2
        radius = min(width, height) // 2 - random.randint(40, 80)
        
        # Toxic colors (greens, yellows, purples)
        toxic_hue = random.choice([0.2, 0.3, 0.8])  # Green, yellow-green, purple
        
        for x in range(width):
            for y in range(height):
                dx = x - center_x
                dy = y - center_y
                dist = math.sqrt(dx*dx + dy*dy)
                
                if dist < radius:
                    # Toxic swirls
                    toxic = math.sin(dist * 0.15 + x * 0.05) * math.cos(dist * 0.15 + y * 0.05)
                    intensity = (toxic + 1) / 2
                    
                    rgb = colorsys.hsv_to_rgb(toxic_hue, 1.0, intensity)
                    r = int(rgb[0] * 255)
                    g = int(rgb[1] * 255)
                    b = int(rgb[2] * 255)
                    
                    pixels[x, y] = (r, g, b)
        
        world_data = {
            'type': 'Toxic World',
            'name': self.generate_toxic_name(),
            'atmosphere': 'Poisonous',
            'gravity': round(random.uniform(0.7, 1.2), 2),
            'temperature': random.randint(30, 200),
            'water': random.randint(0, 50),
            'life': 'None',
            'color': 'Toxic'
        }
        
        return img, world_data
    
    def generate_radiant_world(self, width, height):
        """Glowing/radiant planet"""
        img = Image.new('RGB', (width, height), 'black')
        pixels = img.load()
        
        center_x, center_y = width//2, height//2
        radius = min(width, height) // 2 - random.randint(40, 80)
        
        for x in range(width):
            for y in range(height):
                dx = x - center_x
                dy = y - center_y
                dist = math.sqrt(dx*dx + dy*dy)
                
                if dist < radius:
                    # Radiant glow
                    glow = math.sin(dist * 0.1) * math.cos(x * 0.01) * math.sin(y * 0.01)
                    brightness = (glow + 1) / 2
                    
                    # Bright, glowing colors
                    hue = (dist * 0.01) % 1.0
                    rgb = colorsys.hsv_to_rgb(hue, 0.5, brightness)
                    
                    r = int(rgb[0] * 255)
                    g = int(rgb[1] * 255)
                    b = int(rgb[2] * 255)
                    
                    pixels[x, y] = (r, g, b)
        
        world_data = {
            'type': 'Radiant World',
            'name': self.generate_radiant_name(),
            'atmosphere': 'Glowing',
            'gravity': round(random.uniform(0.4, 0.8), 2),
            'temperature': random.randint(-50, 50),
            'water': random.randint(0, 30),
            'life': 'Unknown',
            'color': 'Luminous'
        }
        
        return img, world_data
    
    def generate_shadow_world(self, width, height):
        """Dark shadow planet"""
        img = Image.new('RGB', (width, height), 'black')
        pixels = img.load()
        
        center_x, center_y = width//2, height//2
        radius = min(width, height) // 2 - random.randint(40, 80)
        
        for x in range(width):
            for y in range(height):
                dx = x - center_x
                dy = y - center_y
                dist = math.sqrt(dx*dx + dy*dy)
                
                if dist < radius:
                    # Shadow patterns
                    shadow = math.sin(dist * 0.12 + x * 0.03) * math.cos(dist * 0.12 + y * 0.03)
                    darkness = (shadow + 1) / 4  # Keep it dark
                    
                    # Dark purples/blacks
                    r = int(40 + 30 * darkness)
                    g = int(20 + 20 * darkness)
                    b = int(60 + 40 * darkness)
                    
                    pixels[x, y] = (r, g, b)
        
        world_data = {
            'type': 'Shadow World',
            'name': self.generate_dark_name(),
            'atmosphere': 'Tenebrous',
            'gravity': round(random.uniform(0.5, 1.0), 2),
            'temperature': random.randint(-150, -50),
            'water': 0,
            'life': 'None',
            'color': 'Dark'
        }
        
        return img, world_data
    
    def generate_prism_world(self, width, height):
        """Prismatic/crystalline world"""
        img = Image.new('RGB', (width, height), 'black')
        pixels = img.load()
        
        center_x, center_y = width//2, height//2
        radius = min(width, height) // 2 - random.randint(40, 80)
        
        for x in range(width):
            for y in range(height):
                dx = x - center_x
                dy = y - center_y
                dist = math.sqrt(dx*dx + dy*dy)
                
                if dist < radius:
                    # Prismatic patterns
                    prism = math.sin(dist * 0.2 + x * 0.06) * math.cos(dist * 0.2 + y * 0.06)
                    intensity = (prism + 1) / 2
                    
                    # Rainbow colors based on angle
                    angle = math.atan2(dy, dx)
                    hue = (angle / (2*math.pi) + 0.5) % 1.0
                    
                    rgb = colorsys.hsv_to_rgb(hue, 1.0, intensity)
                    r = int(rgb[0] * 255)
                    g = int(rgb[1] * 255)
                    b = int(rgb[2] * 255)
                    
                    pixels[x, y] = (r, g, b)
        
        world_data = {
            'type': 'Prism World',
            'name': self.generate_prism_name(),
            'atmosphere': 'Prismatic',
            'gravity': round(random.uniform(0.3, 0.7), 2),
            'temperature': random.randint(-100, 0),
            'water': 0,
            'life': 'None',
            'color': 'Rainbow'
        }
        
        return img, world_data
    
    def generate_chaos_world(self, width, height):
        """Pure chaos - completely random"""
        img = Image.new('RGB', (width, height), 'black')
        pixels = img.load()
        
        center_x, center_y = width//2, height//2
        radius = min(width, height) // 2 - random.randint(40, 80)
        
        for x in range(width):
            for y in range(height):
                dx = x - center_x
                dy = y - center_y
                dist = math.sqrt(dx*dx + dy*dy)
                
                if dist < radius:
                    # Complete chaos
                    chaos = math.sin(dist * random.random() + x * random.random()) * \
                            math.cos(dist * random.random() + y * random.random())
                    chaos = (chaos + 1) / 2
                    
                    # Random colors
                    r = random.randint(0, 255)
                    g = random.randint(0, 255)
                    b = random.randint(0, 255)
                    
                    pixels[x, y] = (r, g, b)
        
        world_data = {
            'type': 'CHAOS WORLD',
            'name': '???',
            'atmosphere': '???',
            'gravity': '???',
            'temperature': '???',
            'water': '???',
            'life': '???',
            'color': 'INDETERMINATE'
        }
        
        return img, world_data
    
    def add_atmosphere(self, img):
        """Add atmospheric glow"""
        draw = ImageDraw.Draw(img)
        width, height = img.size
        center_x, center_y = width//2, height//2
        radius = min(width, height) // 2 - 40
        
        # Add glow layers
        for i in range(5, 0, -1):
            alpha = int(30 / i)
            glow_radius = radius + i * 5
            draw.ellipse([center_x - glow_radius, center_y - glow_radius,
                         center_x + glow_radius, center_y + glow_radius],
                        outline=(200, 200, 255, alpha), width=2)
        
        return img
    
    def add_rings(self, img):
        """Add rings to planet"""
        draw = ImageDraw.Draw(img)
        width, height = img.size
        center_x, center_y = width//2, height//2
        radius = min(width, height) // 3
        
        ring_color = (random.randint(150, 255), 
                     random.randint(150, 255), 
                     random.randint(150, 255))
        
        for i in range(radius + 20, radius + 60, 5):
            draw.ellipse([center_x - i, center_y - i//2,
                         center_x + i, center_y + i//2],
                        outline=ring_color, width=1)
        
        return img
    
    def add_stars(self, img):
        """Add background stars"""
        draw = ImageDraw.Draw(img)
        width, height = img.size
        
        for _ in range(random.randint(100, 300)):
            x = random.randint(0, width-1)
            y = random.randint(0, height-1)
            brightness = random.randint(100, 255)
            draw.point((x, y), fill=(brightness, brightness, brightness))
        
        return img
    
    def generate_planet_name(self):
        """Generate random planet name"""
        prefixes = ["A", "E", "I", "O", "U", "Ka", "Ke", "Ki", "Ko", "Ku",
                   "Ma", "Me", "Mi", "Mo", "Mu", "Na", "Ne", "Ni", "No", "Nu",
                   "Sa", "Se", "Si", "So", "Su", "Ta", "Te", "Ti", "To", "Tu"]
        
        suffixes = ["ra", "ri", "rus", "nia", "na", "tos", "mon", "dor",
                   "th", "xis", "lon", "dar", "kor", "vax", "zir"]
        
        return random.choice(prefixes) + random.choice(suffixes) + \
               " " + random.choice(["Prime", "Secundus", "Major", "Minor", "Beta", "Alpha"])
    
    def generate_alien_name(self):
        """Generate alien-sounding name"""
        prefixes = ["Xy", "Zy", "Qx", "Vx", "Kx", "Gz", "Tz", "Pz"]
        middles = ["lith", "koth", "nath", "zoth", "lath", "roth"]
        suffixes = ["on", "ax", "ox", "ix", "or", "an"]
        
        return random.choice(prefixes) + random.choice(middles) + random.choice(suffixes)
    
    def generate_cold_name(self):
        """Generate cold-sounding name"""
        prefixes = ["Frost", "Ice", "Snow", "Glac", "Cryo", "Frig", "Gel"]
        suffixes = ["ia", "or", "us", "is", "on", "ara", "ora"]
        
        return random.choice(prefixes) + random.choice(suffixes)
    
    def generate_dark_name(self):
        """Generate dark-sounding name"""
        prefixes = ["Umbra", "Noct", "Shadow", "Dark", "Void", "Null", "Abyss"]
        suffixes = ["is", "us", "on", "or", "ara", "ia", "oth"]
        
        return random.choice(prefixes) + random.choice(suffixes)
    
    def generate_toxic_name(self):
        """Generate toxic-sounding name"""
        prefixes = ["Venom", "Tox", "Poison", "Corr", "Acid", "Plague"]
        suffixes = ["is", "us", "on", "ia", "ara", "oth"]
        
        return random.choice(prefixes) + random.choice(suffixes)
    
    def generate_radiant_name(self):
        """Generate radiant-sounding name"""
        prefixes = ["Lux", "Sol", "Radi", "Lumi", "Glow", "Beam", "Flash"]
        suffixes = ["is", "us", "ia", "on", "ara", "or"]
        
        return random.choice(prefixes) + random.choice(suffixes)
    
    def generate_prism_name(self):
        """Generate prismatic name"""
        prefixes = ["Prism", "Cryst", "Gem", "Shard", "Spark", "Rain", "Spectr"]
        suffixes = ["is", "us", "ia", "on", "ara", "um"]
        
        return random.choice(prefixes) + random.choice(suffixes)
    
    def generate_industrial_name(self):
        """Generate industrial name"""
        prefixes = ["Mech", "Tech", "Iron", "Steel", "Forge", "Gear", "Rust"]
        suffixes = ["ia", "us", "on", "or", "is", "ana"]
        
        return random.choice(prefixes) + random.choice(suffixes)
    
    def display_image(self, img):
        """Display on main canvas"""
        canvas_width = self.canvas.winfo_width()
        canvas_height = self.canvas.winfo_height()
        
        if canvas_width > 1 and canvas_height > 1:
            display_img = img.copy()
            display_img.thumbnail((canvas_width, canvas_height), Image.Resampling.LANCZOS)
            self.current_image_tk = ImageTk.PhotoImage(display_img)
            
            self.canvas.delete("all")
            self.canvas.create_image(
                canvas_width // 2,
                canvas_height // 2,
                image=self.current_image_tk
            )
    
    def display_preview(self, img):
        """Display preview in left panel"""
        preview_img = img.copy()
        preview_img.thumbnail((280, 280), Image.Resampling.LANCZOS)
        self.preview_image_tk = ImageTk.PhotoImage(preview_img)
        
        self.preview_canvas.delete("all")
        self.preview_canvas.create_image(
            150, 150,
            image=self.preview_image_tk
        )
    
    def update_info(self, world_data, start_time):
        """Update information panels"""
        gen_time = time.time() - start_time
        
        # Classification
        class_text = f"""
╔════════════════════════╗
║ {world_data['type'].center(22)} ║
║ {world_data['name'].center(22)} ║
╚════════════════════════╝
        """
        self.class_text.delete(1.0, tk.END)
        self.class_text.insert(1.0, class_text)
        
        # Stats
        stats = f"""
PLANETARY DATABASE ENTRY #{self.generation_count:06d}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
SEED: {self.current_seed}
TYPE: {world_data['type']}
NAME: {world_data['name']}

ATMOSPHERE
━━━━━━━━━
• Composition: {world_data['atmosphere']}
• Gravity: {world_data['gravity']} G
• Temperature: {world_data['temperature']}°C
• Water Coverage: {world_data.get('water', 'N/A')}%

COMPOSITION
━━━━━━━━━━
• Surface: {world_data.get('color', 'Unknown')}
• Life Forms: {world_data.get('life', 'None')}
• Rings: {world_data.get('rings', False)}

GENERATION
━━━━━━━━━━
• Time: {gen_time:.3f} seconds
• Resolution: {self.current_image.size[0]}x{self.current_image.size[1]}
• Universe #{self.generation_count:06d}

STATUS: ☑️ Catalogued
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
        """
        
        self.stats_text.delete(1.0, tk.END)
        self.stats_text.insert(1.0, stats)
    
    def on_resize(self, event):
        """Handle canvas resize"""
        if self.current_image:
            self.display_image(self.current_image)
    
    def save_image(self):
        """Save current world"""
        if self.current_image:
            filename = f"WORLD_{self.current_world_data['type']}_{self.current_seed}.png"
            filepath = filedialog.asksaveasfilename(
                defaultextension=".png",
                filetypes=[("PNG files", "*.png"), ("All files", "*.*")],
                initialfile=filename
            )
            if filepath:
                self.current_image.save(filepath)
                messagebox.showinfo("Success", f"World saved!\n{os.path.basename(filepath)}")
    
    def run(self):
        """Start the application"""
        self.window.mainloop()

if __name__ == "__main__":
    print("""
    ╔══════════════════════════════════════════════════════════╗
    ║     🌌 INFINITE UNIVERSE GENERATOR v2.0                 ║
    ║     Every Click = A NEW RANDOM WORLD                    ║
    ║     24 World Types × Infinite Variations                ║
    ╚══════════════════════════════════════════════════════════╝
    """)
    
    app = InfiniteUniverseGenerator()
    app.run()