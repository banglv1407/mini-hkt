"""
roast_engine.py — Template-based Roast Generator
Tạo roast cực chất từ code analysis mà không cần gọi AI
"""
import random
from code_analyzer import CodeProfile

# ============================================================
# ROAST TEMPLATE LIBRARY — Kho tàng câu roast
# ============================================================

OPENING_LINES = [
    "Úi dời ơi! Code gì đây chú Bang? 👀",
    "Cháu vừa uống cà phê xong, đọc code này xong tỉnh luôn khỏi cần! ☕→💀",
    "Cháu đã thấy nhiều code rồi, nhưng code này... đặc biệt. Rất đặc biệt. 🎪",
    "Alert! Alert! Code review khẩn cấp! 🚨",
    "Cháu mở file lên mà tưởng đang đọc tiểu thuyết trinh thám — toàn bí ẩn! 🕵️",
    "Ôi giời ơi, ngồi xuống đi chú, cháu cần nói chuyện nghiêm túc về code này... 😤",
]

# ── Variable naming roasts ──
BAD_NAME_ROASTS = [
    "`{name}` — đặt tên biến kiểu này, chú định làm CIA agent hả chú? Bí mật vãi! 🕵️",
    "{name}? Nghe như tên bài hát Bolero — cũ và không ai hiểu gì cả 🎵",
    "Biến `{name}` — đặt tên lười hơn cả cháu lười dọn phòng! Mô tả cái gì đi chứ! 😤",
    "Nếu đặt tên biến là một cuộc thi, thì `{name}` đã thắng giải... 'bí ẩn nhất' 🏆",
    "`{name}` — cháu đoán chú giữ phím shift lâu quá mỏi tay nên gõ đại đúng không? 😂",
]

VAR_USAGE_ROASTS = [
    "Dùng `var` giữa năm {year} — chú đang code từ thời Internet Explorer 6 hả? 🦖",
    "`var` trong JavaScript năm {year}? Chú là người hoài cổ hay chưa update kiến thức vậy? 📜",
    "Thấy `var` là cháu nhớ tới thời Obama còn làm tổng thống... Wait, lâu thế rồi à? 👴",
]

CONSOLE_LOG_ROASTS = [
    "console.log khắp nơi như tờ rơi quảng cáo! Production cũng để vậy hả chú? 😱",
    "Nhiều console.log thế này, chú định debug hay viết nhật ký? 📔",
    "{count} lần console.log — chắc chú không tin tưởng debugger lắm nhỉ? 🔍",
    "console.log('here') — 'HERE' LÀ ĐÂU? Gửi Google Maps link đi chú! 🗺️",
]

TODO_ROASTS = [
    "`// TODO: fix later` — 'later' trong ngành mình đồng nghĩa với 'never' nha chú 🤡",
    "{count} cái TODO trong code — cháu thấy một nghĩa địa lời hứa ở đây! ⚰️",
    "TODO list dài hơn cả danh sách việc nhà của cháu. Mà cũng chưa làm được cái nào! 📋",
    "TODO = Tối Ơi Đừng Orverthinking. Fix đi chú ơi! 🔨",
]

ZOMBIE_CODE_ROASTS = [
    "Code chết mà vẫn còn trong file — chú mở nghĩa trang code à? 🧟",
    "{count} dòng code bị comment — xóa đi chú! Git đã có lịch sử rồi, không phải viện bảo tàng! 🏛️",
    "Code comment out để đấy làm kỷ niệm hả chú? 'Đây là function đầu tiên tui viết' 🥲",
]

EMPTY_CATCH_ROASTS = [
    "`catch(e) {{}}` — phát hiện lỗi xong thả ngay, nhân đạo quá chú! Nhưng code thì tệ 🎪",
    "Catch rỗng tuếch — kiểu 'thấy bug là nhắm mắt bỏ qua', triết lý sống tích cực mà code tiêu cực! 🙈",
    "Empty catch block — chú xử lý lỗi kiểu 'không thấy là không có' hả? Triết học quá! 🤔",
]

LONG_FUNCTION_ROASTS = [
    "Function này dài {lines} dòng — dài hơn cả phim Hàn Quốc, mà kết cũng buồn y chang! 📺",
    "{lines} dòng trong một function? Chú viết tiểu thuyết hay viết code vậy? 📖",
    "Function dài hơn danh sách đồ ăn cháu muốn ăn — và tin cháu đi, danh sách đó rất dài! 🍜",
    "Tách function ra đi chú, {lines} dòng đọc xong cháu già thêm 3 tuổi! 👴",
]

CALLBACK_HELL_ROASTS = [
    "Callback lồng {depth} tầng — như Inception mà không có Leo DiCaprio cứu chú đâu! 🌪️",
    "Nested callback sâu hơn cả hố đen vũ trụ. Promise hoặc async/await đi chú! 🕳️",
]

MAGIC_NUMBER_ROASTS = [
    "Số {num} từ trên trời rơi xuống — có ý nghĩa tâm linh gì không chú? 🔮",
    "Magic number `{num}` — cháu đoán đây là ngày sinh của crush chú? Hay số may mắn? 🎰",
    "`{num}` — không comment, không constant, không mercy. YOLO! 🎲",
]

ANY_TYPE_ROASTS = [
    "`any` type — lối thoát của kẻ lười biếng trong TypeScript. Mạnh dạn định type đi chú! 🦥",
    "{count} cái `any` — TypeScript của chú đang dần biến thành AnyScript rồi! 🙃",
    "`any` nhiều thế thì dùng JavaScript cho khỏe, cần gì TypeScript? 🤷",
]

NO_ERROR_HANDLING_ROASTS = [
    "Gọi API mà không có try-catch? YOLO-driven development! Sống chết có số! 🎲",
    "Không error handling — chú tin tưởng server người ta đến thế sao? Cảm động! Nhưng code tệ! 😭",
    "Network request không catch lỗi — như đi mưa không mang áo mưa. Ướt nhẹp! 🌧️",
]

TOO_GOOD_ROASTS = [
    "Ủa? Code này... sạch quá? Chú là robot hả? Người viết sao sạch nổi thế này? 👽",
    "Cháu đọc đi đọc lại vẫn không tìm ra lỗi. Chú làm cháu thất nghiệp mất! 🏳️",
    "Code sạch, đẹp, chuẩn — thôi cháu xin đầu hàng, chú quá siêu! 🙇",
    "Code này ngon hơn cả code cháu viết. Cháu ghen tị quá đi! 😤✨",
]

EMPTY_CODE_ROASTS = [
    "Code đâu chú? Trống trơn như tủ lạnh nhà sinh viên! 🫗",
    "Không có code để roast — cháu buồn quá! Cho cháu ít dòng nào đó đi! 🥺",
]

CLOSING_TIPS = {
    "bad_variable_names": "💡 *Mẹo:* Đặt tên biến mô tả rõ ràng — `userAge` thay vì `x`, code dễ đọc hơn 100 lần!",
    "var_usage_js": "💡 *Mẹo:* Dùng `let` và `const` thay `var`. Không phải năm 2015 nữa đâu chú! ES6 đã ra mắt 10 năm rồi!",
    "console_log_abuse": "💡 *Mẹo:* Dùng debugger hoặc logging library hẳn hoi, đừng để console.log sót lên production!",
    "empty_catch_yolo": "💡 *Mẹo:* Luôn xử lý lỗi trong catch — ít nhất log ra để biết bug ở đâu. Im lặng là chết!",
    "long_function": "💡 *Mẹo:* Mỗi function chỉ nên làm MỘT việc. Tách ra thành hàm nhỏ 10-20 dòng cho dễ test!",
    "callback_hell": "💡 *Mẹo:* Dùng async/await hoặc Promise chain để code phẳng đẹp hơn. Callback lồng là cổ rồi!",
    "magic_numbers": "💡 *Mẹo:* Đặt tên constant cho mọi số có ý nghĩa. `MAX_RETRIES = 3` dễ hiểu hơn con số 3 cô đơn!",
    "any_type_abuse": "💡 *Mẹo:* TypeScript cho chú sức mạnh — dùng generic, interface, hoặc ít nhất là `unknown` thay `any`!",
    "todo_graveyard": "💡 *Mẹo:* Mỗi TODO nên có ticket JIRA/Trello đi kèm. Không thì nó thành NEVERDO như chơi!",
    "zombie_code": "💡 *Mẹo:* Git đã lưu lịch sử rồi. Code không dùng thì xóa thẳng tay, đừng comment out!",
    "no_error_handling_yolo": "💡 *Mẹo:* Wrap code bất đồng bộ trong try-catch, network call phải có timeout + retry + fallback!",
}


def generate_template_roast(profile: CodeProfile, code_snippet: str = "") -> dict:
    """Generate a roast from templates based on code analysis"""
    import datetime
    year = datetime.datetime.now().year
    
    parts = []
    intensity = "🌶️"  # default mild
    
    # 1. Opening
    parts.append(random.choice(OPENING_LINES))
    parts.append("")
    
    # 2. Pattern-specific roasts
    roast_count = 0
    
    if "empty_code" in profile.patterns:
        parts.append(random.choice(EMPTY_CODE_ROASTS))
        roast_count += 1
    
    if "bad_variable_names" in profile.patterns and profile.bad_names:
        name = random.choice(profile.bad_names)
        parts.append(random.choice(BAD_NAME_ROASTS).format(name=name))
        roast_count += 1
    
    if "var_usage_js" in profile.patterns:
        parts.append(random.choice(VAR_USAGE_ROASTS).format(year=year))
        roast_count += 1
    
    if "console_log_abuse" in profile.patterns:
        template = random.choice(CONSOLE_LOG_ROASTS)
        parts.append(template.format(count=profile.console_log_count))
        roast_count += 1
    
    if "console_log_massacre" in profile.patterns:
        parts.append(f"Trời ơi {profile.console_log_count} lần console.log! Chú có phải đang debug hay đang viết blog vậy? 📝")
        roast_count += 1
    
    if "todo_graveyard" in profile.patterns:
        parts.append(random.choice(TODO_ROASTS).format(count=profile.todo_count))
        roast_count += 1
    
    if "zombie_code" in profile.patterns:
        parts.append(random.choice(ZOMBIE_CODE_ROASTS).format(count=profile.commented_code_lines))
        roast_count += 1
    
    if "empty_catch_yolo" in profile.patterns:
        parts.append(random.choice(EMPTY_CATCH_ROASTS))
        roast_count += 1
    
    if "long_function" in profile.patterns:
        parts.append(random.choice(LONG_FUNCTION_ROASTS).format(lines=profile.longest_function_lines))
        roast_count += 1
    
    if "function_novel" in profile.patterns:
        parts.append(f"Function dài nhất {profile.longest_function_lines} dòng — cháu không đọc hết vì... cháu sợ mất ngủ! 😱")
        roast_count += 1
    
    if "callback_hell" in profile.patterns:
        parts.append(random.choice(CALLBACK_HELL_ROASTS).format(depth=profile.nested_callback_depth))
        roast_count += 1
    
    if "magic_numbers" in profile.patterns and profile.magic_numbers:
        num = random.choice(profile.magic_numbers)
        parts.append(random.choice(MAGIC_NUMBER_ROASTS).format(num=num))
        roast_count += 1
    
    if "any_type_abuse" in profile.patterns:
        parts.append(random.choice(ANY_TYPE_ROASTS).format(count=profile.any_type_count))
        roast_count += 1
    
    if "no_error_handling_yolo" in profile.patterns:
        parts.append(random.choice(NO_ERROR_HANDLING_ROASTS))
        roast_count += 1
    
    if "too_good" in profile.patterns:
        parts.append(random.choice(TOO_GOOD_ROASTS))
        roast_count += 1
    
    # 3. Determine intensity
    if roast_count <= 1:
        intensity = "🌶️ MILD"
        fire_emoji = "🌶️"
    elif roast_count <= 3:
        intensity = "🌶️🌶️ MEDIUM"
        fire_emoji = "🔥"
    elif roast_count <= 5:
        intensity = "🔥🔥 SPICY"
        fire_emoji = "🔥🔥"
    else:
        intensity = "☠️ NUCLEAR"
        fire_emoji = "💀🔥☠️"
    
    # 4. Closing tip
    parts.append("")
    tips_given = []
    for pattern in profile.patterns:
        if pattern in CLOSING_TIPS and pattern not in tips_given:
            parts.append(CLOSING_TIPS[pattern])
            tips_given.append(pattern)
    
    if not tips_given and profile.patterns:
        parts.append("💡 *Mẹo chung:* Code sạch = bug ít = ngủ ngon hơn. Refactor dần đi chú!")
    
    # 5. Verdict
    parts.append("")
    parts.append(f"**Verdict: {intensity}** | Score: {min(roast_count * 2.5, 10):.1f}/10")
    
    roast_text = "\n".join(parts)
    
    return {
        "roast": roast_text,
        "intensity": intensity,
        "patterns_found": profile.patterns,
        "score": min(roast_count * 2.5, 10),
        "stats": {
            "total_lines": profile.total_lines,
            "total_functions": profile.total_functions,
            "language": profile.language,
            "var_count": profile.var_count,
            "console_log_count": profile.console_log_count,
            "todo_count": profile.todo_count,
            "empty_catch_count": profile.empty_catch_count,
        }
    }
