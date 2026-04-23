import re

file_path = "/Users/admin/Downloads/ClaudeCodingArea/WebitesTattoo/index.html"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

img_url = "https://instagram.fada1-13.fna.fbcdn.net/v/t51.2885-19/450864088_884285260398895_4369710231234665649_n.jpg?efg=eyJ2ZW5jb2RlX3RhZyI6InByb2ZpbGVfcGljLmRqYW5nby4xMDc5LmMyIn0&_nc_ht=instagram.fada1-13.fna.fbcdn.net&_nc_cat=107&_nc_oc=Q6cZ2gGIdFdGubUxfn8t_vuNfL8qHnD4o1tVIfoZK1CXHHpz7n3JNDqfdUHEFUsy0T2rdFQ&_nc_ohc=qRwnQd8Xx_wQ7kNvwGWE4pU&_nc_gid=yyxUllpEajUjX68X74p2-Q&edm=APoiHPcBAAAA&ccb=7-5&oh=00_Af2z0hTL5SzMPLVkNQNM7dzAUMdFeaS2pAkZGs_1JCvANA&oe=69F02A61&_nc_sid=22de04"

new_hero = f"""
    <!-- HERO (Cinematic Image Background) -->
    <main>
        <section class="relative h-[100dvh] w-full flex items-center justify-center overflow-hidden">
            <!-- Background Image Scrub -->
            <div class="absolute inset-0 w-full h-full z-0 overflow-hidden">
                <div class="absolute inset-0 bg-gradient-to-b from-base/50 via-base/20 to-base z-10 pointer-events-none"></div>
                <img 
                    id="hero-bg"
                    src="{img_url}" 
                    class="w-full h-full object-cover opacity-60 filter grayscale contrast-125"
                    alt="Necip Ersoy"
                />
            </div>

            <!-- Content -->
            <div class="relative z-10 text-center w-full max-w-[1400px] px-4 flex flex-col items-center hero-content pt-20">
                <h1 class="hero-anim font-serif text-[clamp(4rem,14vw,14rem)] leading-[0.8] tracking-tighter uppercase text-ink drop-shadow-2xl">
                    NECİP <span class="text-gold italic pl-2">ERSOY</span>
                </h1>
                
                <div class="hero-anim mt-12 md:mt-20 flex flex-col items-center gap-2">
                    <h2 class="font-serif text-3xl md:text-5xl italic text-ink/90 tracking-wide">A Life Long Luxury</h2>
                    <p class="font-sans text-xs md:text-sm text-gold tracking-[0.4em] uppercase font-medium">
                        Get it right.
                    </p>
                </div>
            </div>
            
            <div class="absolute bottom-12 left-1/2 -translate-x-1/2 z-10 flex flex-col items-center gap-4 hero-anim opacity-50">
                <span class="font-sans text-[10px] tracking-[0.3em] uppercase">Scroll</span>
                <div class="w-[1px] h-12 bg-white/30 overflow-hidden relative">
                    <div class="w-full h-full bg-white absolute top-[-100%] animate-[scrollLine_2s_ease-in-out_infinite]"></div>
                </div>
            </div>
        </section>
"""

# Replace the old hero section
old_hero_start = content.find('<!-- HERO (Cinematic Video Background) -->')
old_hero_end = content.find('<!-- FLOATING GRID (Like "Masters of craft" in Calgary site) -->')

if old_hero_start != -1 and old_hero_end != -1:
    content = content[:old_hero_start] + new_hero + "\n        " + content[old_hero_end:]

# Fix the GSAP animation script to do Ping-Pong zoom and parallax
old_gsap_start = content.find('// --- HERO VIDEO SCRUB / PARALLAX ---')
old_gsap_end = content.find('// --- FLOATING GRID (Masters of Craft) ---')

new_gsap = """// --- HERO IMAGE PING-PONG SCRUB / PARALLAX ---
        // As you scroll down, it scales up and moves down. Scrub makes it reverse (ping-pong) precisely on scroll up.
        gsap.fromTo('#hero-bg', 
            { scale: 1, yPercent: 0, opacity: 0.6 },
            {
                scale: 1.15,
                yPercent: 15,
                opacity: 0.2, // Fade out softly matching An Tattoo style depth
                ease: 'none',
                scrollTrigger: {
                    trigger: '.hero-content',
                    start: 'top 50%',
                    end: 'bottom top',
                    scrub: true // This guarantees the ping-pong effect perfectly tied to scrollbar
                }
            }
        );
        
        gsap.to('.hero-content', {
            yPercent: 40,
            opacity: 0,
            ease: 'none',
            scrollTrigger: {
                trigger: '.hero-content',
                start: 'top 30%',
                end: 'bottom top',
                scrub: true
            }
        });

        """

if old_gsap_start != -1 and old_gsap_end != -1:
    content = content[:old_gsap_start] + new_gsap + content[old_gsap_end:]

with open(file_path, "w", encoding="utf-8") as f:
    f.write(content)

