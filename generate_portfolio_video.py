import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import os
import imageio_ffmpeg

# Paths
VIDEO_DIR = "public/videos"
OUTPUT_PATH = "public/combined_portfolio.mp4"

# Canvas dimensions
WIDTH, HEIGHT = 1280, 720
FPS = 24

# Font setup
def get_font(size, bold=False):
    font_path = "C:\\Windows\\Fonts\\segoeuib.ttf" if bold else "C:\\Windows\\Fonts\\segoeui.ttf"
    if not os.path.exists(font_path):
        font_path = "C:\\Windows\\Fonts\\arialbd.ttf" if bold else "C:\\Windows\\Fonts\\arial.ttf"
    try:
        return ImageFont.truetype(font_path, size)
    except Exception:
        return ImageFont.load_default()

# Colors
COLOR_BG_OVERLAY = (15, 23, 42, 210)  # Dark slate transparent card
COLOR_ACCENT = (56, 189, 248)        # Sky blue / Cyan
COLOR_ACCENT_ALT = (168, 85, 247)    # Purple / Violet
COLOR_WHITE = (255, 255, 255)
COLOR_TEXT_MUTED = (203, 213, 225)
COLOR_CARD_BORDER = (56, 189, 248, 100)

def draw_rounded_rect(draw, box, radius, fill, outline=None, width=1):
    x1, y1, x2, y2 = box
    draw.rounded_rectangle([x1, y1, x2, y2], radius=radius, fill=fill, outline=outline, width=width)

def render_scene_1(bg_img, progress):
    # Hero Scene
    img = bg_img.convert("RGBA")
    overlay = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    
    # Hero Card Container
    card_w, card_h = 960, 480
    cx, cy = (WIDTH - card_w) // 2, (HEIGHT - card_h) // 2
    draw_rounded_rect(draw, (cx, cy, cx + card_w, cy + card_h), 24, COLOR_BG_OVERLAY, outline=(56, 189, 248, 180), width=2)
    
    # Title
    font_title = get_font(64, bold=True)
    draw.text((WIDTH // 2, cy + 80), "SHREYA SINGH", font=font_title, fill=COLOR_WHITE, anchor="mm")
    
    # Accent Line
    draw.line([(WIDTH // 2 - 150, cy + 130), (WIDTH // 2 + 150, cy + 130)], fill=COLOR_ACCENT, width=4)
    
    # Badges
    font_badge = get_font(22, bold=True)
    badges = ["Software Engineer", "Competitive Programmer", "Full Stack Developer"]
    total_badge_w = 0
    padding = 24
    badge_widths = []
    for b in badges:
        bbox = font_badge.getbbox(b)
        w = bbox[2] - bbox[0] + padding * 2
        badge_widths.append(w)
    total_badge_w = sum(badge_widths) + 20 * (len(badges) - 1)
    
    start_bx = (WIDTH - total_badge_w) // 2
    by = cy + 180
    bh = 46
    for i, b in enumerate(badges):
        bw = badge_widths[i]
        draw_rounded_rect(draw, (start_bx, by, start_bx + bw, by + bh), 12, (30, 41, 59, 230), outline=COLOR_ACCENT_ALT, width=2)
        draw.text((start_bx + bw // 2, by + bh // 2), b, font=font_badge, fill=COLOR_ACCENT, anchor="mm")
        start_bx += bw + 20
        
    # Tagline
    font_tagline = get_font(26, bold=False)
    draw.text((WIDTH // 2, cy + 320), "Engineering the Future, One Algorithm at a Time", font=font_tagline, fill=COLOR_TEXT_MUTED, anchor="mm")
    
    # Combine
    out = Image.alpha_composite(img, overlay)
    return cv2.cvtColor(np.array(out.convert("RGB")), cv2.COLOR_RGB2BGR)

def render_scene_2(bg_img, progress):
    # About Scene
    img = bg_img.convert("RGBA")
    overlay = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    
    # Header Banner
    draw_rounded_rect(draw, (60, 40, 360, 95), 16, COLOR_BG_OVERLAY, outline=COLOR_ACCENT, width=2)
    font_head = get_font(32, bold=True)
    draw.text((210, 67), "ABOUT ME", font=font_head, fill=COLOR_WHITE, anchor="mm")
    
    # Content Card
    card_w, card_h = 1160, 530
    cx, cy = 60, 125
    draw_rounded_rect(draw, (cx, cy, cx + card_w, cy + card_h), 24, COLOR_BG_OVERLAY, outline=(255, 255, 255, 60), width=2)
    
    paragraphs = [
        "Computer Science undergraduate passionate about full-stack development, AI, and problem-solving.",
        "I build scalable web applications using React.js, Node.js, Express.js, and PostgreSQL while continuously improving my DSA skills through competitive programming.",
        "I enjoy turning ideas into practical, user-friendly software that creates real-world impact."
    ]
    
    font_para = get_font(24, bold=False)
    py = cy + 45
    for p in paragraphs:
        # Paragraph box
        draw_rounded_rect(draw, (cx + 40, py, cx + card_w - 40, py + 120), 16, (30, 41, 59, 200), outline=(56, 189, 248, 100), width=1)
        # Bullet indicator
        draw.ellipse([cx + 65, py + 55, cx + 77, py + 67], fill=COLOR_ACCENT)
        
        # Wrapped text manually or cleanly formatted
        lines = []
        words = p.split()
        curr_line = ""
        for w in words:
            test_line = curr_line + (" " if curr_line else "") + w
            if font_para.getbbox(test_line)[2] < 1000:
                curr_line = test_line
            else:
                lines.append(curr_line)
                curr_line = w
        if curr_line:
            lines.append(curr_line)
            
        ly = py + (120 - len(lines)*32) // 2 + 12
        for line in lines:
            draw.text((cx + 95, ly), line, font=font_para, fill=COLOR_WHITE)
            ly += 32
            
        py += 150

    out = Image.alpha_composite(img, overlay)
    return cv2.cvtColor(np.array(out.convert("RGB")), cv2.COLOR_RGB2BGR)

def render_scene_3(bg_img, progress):
    # Skills Scene
    img = bg_img.convert("RGBA")
    overlay = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    
    # Header Banner
    draw_rounded_rect(draw, (60, 30, 420, 80), 14, COLOR_BG_OVERLAY, outline=COLOR_ACCENT, width=2)
    font_head = get_font(28, bold=True)
    draw.text((240, 55), "SKILLS & EXPERTISE", font=font_head, fill=COLOR_WHITE, anchor="mm")
    
    categories = [
        ("Programming Languages", ["C", "C++", "Python", "JavaScript"]),
        ("Frameworks & Libraries", ["HTML5", "CSS3", "React.js", "Node.js", "Express.js", "Tailwind CSS"]),
        ("Developer Tools", ["Git", "GitHub", "VS Code"]),
        ("Cloud & Database", ["MongoDB", "PostgreSQL", "SQL", "REST APIs"]),
        ("Coursework", ["Data Structures & Algorithms", "Object-Oriented Programming", "Discrete Math", "Digital Logic"]),
        ("Areas of Interest", ["Competitive Programming", "Software Dev", "Problem Solving", "Full Stack Dev"])
    ]
    
    font_cat = get_font(20, bold=True)
    font_item = get_font(17, bold=False)
    
    col_w = 366
    row_h = 270
    start_x = 60
    start_y = 100
    
    for idx, (cat_title, items) in enumerate(categories):
        r = idx // 3
        c = idx % 3
        x = start_x + c * (col_w + 30)
        y = start_y + r * (row_h + 20)
        
        draw_rounded_rect(draw, (x, y, x + col_w, y + row_h), 18, COLOR_BG_OVERLAY, outline=(168, 85, 247, 140), width=2)
        
        # Category Title
        draw_rounded_rect(draw, (x + 15, y + 15, x + col_w - 15, y + 55), 10, (30, 41, 59, 240))
        draw.text((x + col_w // 2, y + 35), cat_title, font=font_cat, fill=COLOR_ACCENT, anchor="mm")
        
        # Skill pills / badges
        px, py = x + 20, y + 75
        for item in items:
            bbox = font_item.getbbox(item)
            iw = bbox[2] - bbox[0] + 24
            ih = 36
            if px + iw > x + col_w - 15:
                px = x + 20
                py += 46
            draw_rounded_rect(draw, (px, py, px + iw, py + ih), 8, (15, 23, 42, 220), outline=(255, 255, 255, 80), width=1)
            draw.text((px + iw // 2, py + ih // 2), item, font=font_item, fill=COLOR_WHITE, anchor="mm")
            px += iw + 10

    out = Image.alpha_composite(img, overlay)
    return cv2.cvtColor(np.array(out.convert("RGB")), cv2.COLOR_RGB2BGR)

def render_scene_4(bg_img, progress):
    # Projects Scene
    img = bg_img.convert("RGBA")
    overlay = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    
    # Header Banner
    draw_rounded_rect(draw, (60, 30, 380, 80), 14, COLOR_BG_OVERLAY, outline=COLOR_ACCENT, width=2)
    font_head = get_font(28, bold=True)
    draw.text((220, 55), "FEATURED PROJECTS", font=font_head, fill=COLOR_WHITE, anchor="mm")
    
    projects = [
        {
            "name": "Oasis",
            "tagline": "One platform for every campus event",
            "desc": "A centralized college event management platform developed by a team of 4.",
            "features": ["Student Portal", "Organizer Dashboard", "Admin Panel", "Event Reg", "Attendance", "Auto Certificates"],
            "github": "https://github.com/shreyasingh-new/oasis"
        },
        {
            "name": "InterviewAce AI",
            "tagline": "AI-Powered Interview Preparation SaaS",
            "desc": "Architected full-stack SaaS using React, Node, Express, PostgreSQL, Neon & Render.",
            "features": ["Resume Analysis", "JD Matching", "AI Mock Interviews", "Analytics Dash", "Auth", "Profile Mgmt"],
            "github": "https://github.com/ShreyaSingh-945/InterviewAceAI"
        }
    ]
    
    font_pname = get_font(30, bold=True)
    font_ptag = get_font(18, bold=True)
    font_pdesc = get_font(18, bold=False)
    font_feat = get_font(15, bold=False)
    font_git = get_font(16, bold=True)
    
    pw = 565
    ph = 590
    for idx, proj in enumerate(projects):
        px = 60 + idx * (pw + 30)
        py = 100
        draw_rounded_rect(draw, (px, py, px + pw, py + ph), 20, COLOR_BG_OVERLAY, outline=COLOR_ACCENT, width=2)
        
        # Title & Tagline
        draw.text((px + 25, py + 30), proj["name"], font=font_pname, fill=COLOR_ACCENT)
        draw.text((px + 25, py + 75), proj["tagline"], font=font_ptag, fill=COLOR_ACCENT_ALT)
        
        # Desc
        draw_rounded_rect(draw, (px + 20, py + 110, px + pw - 20, py + 190), 12, (30, 41, 59, 200))
        lines = []
        words = proj["desc"].split()
        curr = ""
        for w in words:
            if font_pdesc.getbbox(curr + " " + w)[2] < pw - 60:
                curr += (" " if curr else "") + w
            else:
                lines.append(curr)
                curr = w
        if curr: lines.append(curr)
        ly = py + 125
        for l in lines:
            draw.text((px + 35, ly), l, font=font_pdesc, fill=COLOR_WHITE)
            ly += 26
            
        # Features Title
        draw.text((px + 25, py + 210), "Key Features & Modules:", font=font_ptag, fill=COLOR_WHITE)
        
        # Features Badges
        fx, fy = px + 25, py + 245
        for f in proj["features"]:
            bbox = font_feat.getbbox(f)
            fw = bbox[2] - bbox[0] + 20
            fh = 32
            if fx + fw > px + pw - 20:
                fx = px + 25
                fy += 40
            draw_rounded_rect(draw, (fx, fy, fx + fw, fy + fh), 8, (15, 23, 42, 220), outline=(255,255,255,60))
            draw.text((fx + fw//2, fy + fh//2), f, font=font_feat, fill=COLOR_TEXT_MUTED, anchor="mm")
            fx += fw + 10
            
        # GitHub Button Card
        gy = py + ph - 85
        draw_rounded_rect(draw, (px + 20, gy, px + pw - 20, gy + 60), 14, (30, 41, 59, 240), outline=COLOR_ACCENT, width=2)
        draw.text((px + 35, gy + 30), "🔗 GitHub Repo:", font=font_git, fill=COLOR_WHITE, anchor="lm")
        # Shorten display or show full
        git_url_display = proj["github"].replace("https://github.com/", "github.com/")
        draw.text((px + pw - 35, gy + 30), git_url_display, font=font_git, fill=COLOR_ACCENT, anchor="rm")

    out = Image.alpha_composite(img, overlay)
    return cv2.cvtColor(np.array(out.convert("RGB")), cv2.COLOR_RGB2BGR)

def render_scene_5(bg_img, progress):
    # Achievements & Leadership Scene
    img = bg_img.convert("RGBA")
    overlay = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    
    # Header Banner
    draw_rounded_rect(draw, (60, 30, 520, 80), 14, COLOR_BG_OVERLAY, outline=COLOR_ACCENT, width=2)
    font_head = get_font(28, bold=True)
    draw.text((290, 55), "ACHIEVEMENTS & LEADERSHIP", font=font_head, fill=COLOR_WHITE, anchor="mm")
    
    # Left Box: Achievements
    box_w = 565
    box_h = 590
    draw_rounded_rect(draw, (60, 100, 60 + box_w, 100 + box_h), 20, COLOR_BG_OVERLAY, outline=COLOR_ACCENT, width=2)
    
    font_stitle = get_font(26, bold=True)
    draw.text((90, 130), "🏆 Key Achievements", font=font_stitle, fill=COLOR_ACCENT)
    
    # Hackathon Box
    draw_rounded_rect(draw, (85, 180, 60 + box_w - 25, 270), 14, (30, 41, 59, 220), outline=(234, 179, 8, 180), width=2)
    font_hack = get_font(20, bold=True)
    font_hack_sub = get_font(18, bold=False)
    draw.text((110, 205), "🥈 2nd Place — CSSE Hackathon", font=font_hack, fill=(250, 204, 21))
    draw.text((110, 240), "Organized by Computer Society of Software Engineers", font=font_hack_sub, fill=COLOR_TEXT_MUTED)
    
    # Ratings Title
    draw.text((90, 300), "⚡ Competitive Programming Ratings", font=get_font(22, bold=True), fill=COLOR_WHITE)
    
    ratings = [
        ("Codeforces Max Rating", "845", (59, 130, 246)),
        ("CodeChef Max Rating", "1141", (168, 85, 247)),
        ("LeetCode Max Rating", "1383", (249, 115, 22))
    ]
    ry = 345
    font_rname = get_font(19, bold=False)
    font_rval = get_font(24, bold=True)
    for rname, rval, rcol in ratings:
        draw_rounded_rect(draw, (85, ry, 60 + box_w - 25, ry + 65), 12, (15, 23, 42, 220), outline=rcol, width=2)
        draw.text((110, ry + 32), rname, font=font_rname, fill=COLOR_WHITE, anchor="lm")
        draw.text((60 + box_w - 45, ry + 32), rval, font=font_rval, fill=rcol, anchor="rm")
        ry += 80
        
    # Right Box: Leadership
    lx = 655
    draw_rounded_rect(draw, (lx, 100, lx + box_w, 100 + box_h), 20, COLOR_BG_OVERLAY, outline=COLOR_ACCENT_ALT, width=2)
    draw.text((lx + 30, 130), "🌟 Leadership & Responsibility", font=font_stitle, fill=COLOR_ACCENT_ALT)
    
    # Role Card
    draw_rounded_rect(draw, (lx + 25, 180, lx + box_w - 25, 270), 14, (30, 41, 59, 220), outline=COLOR_ACCENT_ALT, width=2)
    draw.text((lx + 45, 205), "Executive Member", font=get_font(22, bold=True), fill=COLOR_WHITE)
    draw.text((lx + 45, 240), "The Social Engineers' Board", font=get_font(20, bold=True), fill=COLOR_ACCENT)
    
    # Initiatives
    draw.text((lx + 30, 300), "Key Initiatives Anchored:", font=get_font(22, bold=True), fill=COLOR_WHITE)
    
    initiatives = [
        ("DRISHYAA", "Career counselling session organized for 400+ students"),
        ("RESUMEX", "Online resume workshop anchored for 200+ students")
    ]
    iy = 345
    for iname, idesc in initiatives:
        draw_rounded_rect(draw, (lx + 25, iy, lx + box_w - 25, iy + 105), 14, (15, 23, 42, 220), outline=(56, 189, 248, 100), width=1)
        draw.text((lx + 45, iy + 30), f"📌 {iname}", font=get_font(20, bold=True), fill=COLOR_ACCENT)
        draw.text((lx + 45, iy + 68), idesc, font=get_font(17, bold=False), fill=COLOR_TEXT_MUTED)
        iy += 125

    out = Image.alpha_composite(img, overlay)
    return cv2.cvtColor(np.array(out.convert("RGB")), cv2.COLOR_RGB2BGR)

def render_scene_6(bg_img, progress):
    # Contact / Ending Scene
    img = bg_img.convert("RGBA")
    overlay = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    
    # Center Card Container
    card_w, card_h = 1000, 560
    cx, cy = (WIDTH - card_w) // 2, (HEIGHT - card_h) // 2
    draw_rounded_rect(draw, (cx, cy, cx + card_w, cy + card_h), 24, COLOR_BG_OVERLAY, outline=COLOR_ACCENT, width=2)
    
    font_head = get_font(54, bold=True)
    draw.text((WIDTH // 2, cy + 70), "GET IN TOUCH", font=font_head, fill=COLOR_WHITE, anchor="mm")
    
    font_sub = get_font(28, bold=True)
    draw.text((WIDTH // 2, cy + 140), "Let's build something amazing together.", font=font_sub, fill=COLOR_ACCENT)
    
    # Message Box
    draw_rounded_rect(draw, (cx + 50, cy + 195, cx + card_w - 50, cy + 315), 16, (30, 41, 59, 220), outline=(255, 255, 255, 60))
    msg = "I'm always excited to connect with fellow developers, explore new opportunities, and collaborate on innovative projects. Let's create something extraordinary!"
    
    font_msg = get_font(22, bold=False)
    lines = []
    words = msg.split()
    curr = ""
    for w in words:
        if font_msg.getbbox(curr + " " + w)[2] < card_w - 140:
            curr += (" " if curr else "") + w
        else:
            lines.append(curr)
            curr = w
    if curr: lines.append(curr)
    
    my = cy + 225
    for l in lines:
        draw.text((WIDTH // 2, my), l, font=font_msg, fill=COLOR_TEXT_MUTED, anchor="mm")
        my += 34
        
    # Email Button / Card
    ey = cy + 360
    draw_rounded_rect(draw, (cx + 150, ey, cx + card_w - 150, ey + 90), 20, (15, 23, 42, 240), outline=COLOR_ACCENT_ALT, width=3)
    draw.text((WIDTH // 2, ey + 30), "📧 DIRECT EMAIL:", font=get_font(18, bold=True), fill=COLOR_TEXT_MUTED, anchor="mm")
    draw.text((WIDTH // 2, ey + 62), "singhshreya8637@gmail.com", font=get_font(28, bold=True), fill=COLOR_ACCENT, anchor="mm")

    out = Image.alpha_composite(img, overlay)
    return cv2.cvtColor(np.array(out.convert("RGB")), cv2.COLOR_RGB2BGR)

# Mapping scenes to functions
SCENE_RENDERERS = [
    render_scene_1,
    render_scene_2,
    render_scene_3,
    render_scene_4,
    render_scene_5,
    render_scene_6
]

def main():
    print("Initializing video processing pipeline...")
    ffmpeg_exe = imageio_ffmpeg.get_ffmpeg_exe()
    
    # We will use OpenCV to read each video and imageio-ffmpeg writer to output encoded mp4
    import subprocess
    
    cmd = [
        ffmpeg_exe,
        '-y',
        '-f', 'rawvideo',
        '-vcodec', 'rawvideo',
        '-s', f'{WIDTH}x{HEIGHT}',
        '-pix_fmt', 'bgr24',
        '-r', str(FPS),
        '-i', '-',
        '-c:v', 'libx264',
        '-pix_fmt', 'yuv420p',
        '-crf', '18',
        '-preset', 'fast',
        OUTPUT_PATH
    ]
    
    process = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    
    total_frames_written = 0
    
    for i in range(1, 7):
        video_file = os.path.join(VIDEO_DIR, f"{i}.mp4")
        print(f"Processing Scene {i} from {video_file}...")
        cap = cv2.VideoCapture(video_file)
        if not cap.isOpened():
            print(f"Error opening {video_file}")
            continue
            
        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        frame_idx = 0
        renderer = SCENE_RENDERERS[i - 1]
        
        while True:
            ret, frame = cap.read()
            if not ret:
                break
                
            progress = frame_idx / max(1, total_frames - 1)
            # Frame is BGR from OpenCV, convert to RGB PIL Image for compositing
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            pil_img = Image.fromarray(rgb_frame)
            
            # Render styled overlay frame
            composited_bgr = renderer(pil_img, progress)
            
            # Write to ffmpeg pipeline
            process.stdin.write(composited_bgr.tobytes())
            frame_idx += 1
            total_frames_written += 1
            
        cap.release()
        print(f"Finished Scene {i} ({frame_idx} frames).")
        
    process.stdin.close()
    process.wait()
    print(f"Successfully generated final combined video at {OUTPUT_PATH}! Total frames: {total_frames_written}")

if __name__ == "__main__":
    main()
