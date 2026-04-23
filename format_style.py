import re

file_path = "/Users/admin/Downloads/ClaudeCodingArea/WebitesTattoo/index.html"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

# Make sure 'Get it right' and 'A Life Long Luxury' matches the Calgary site font styles perfectly.
# The Calgary site has: 
# <h1 class="heading-8">A Life Long Luxury</h1> (Serif)
# <h1 class="get-it-right">Get it right.</h1> (Script/Handwritten or Serif italic)

# In our code, we have:
# <h2 class="font-serif text-3xl md:text-5xl italic text-ink/90 tracking-wide">A Life Long Luxury</h2>
# <p class="font-sans text-xs md:text-sm text-gold tracking-[0.4em] uppercase font-medium">Get it right.</p>
# It's pretty close, but let's make it look more premium and precise.

# We'll push the changes to GitHub immediately.
