# SKILL.md — Roast Code Pipeline

## Trigger

This skill is triggered when:
- User says "roast this code", "chửi code", "review this", "code này tệ không"
- User pastes code into the Roast My Code web UI
- User provides a GitHub URL to a file or repo

## Workflow

### Step 1: Receive Input

Two input modes:
- **Direct Paste**: Raw code text from the user
- **GitHub URL**: Fetch code from GitHub (raw URL, public repos only)

### Step 2: Analyze Code

Before roasting, scan for these **roast triggers**:

| Pattern | Roast Angle |
|---------|-------------|
| `var ` (instead of let/const) | "var lâu đời hơn cả CD cát-sét" |
| `console.log("here")` | "here là đâu? Tọa độ GPS?" |
| Function > 50 lines | "Function này có bảo hiểm nhân thọ chưa?" |
| Nested callback > 3 levels | "Callback hell — có cần bản đồ không?" |
| `catch(e) {}` or `catch` with no body | "Bắt lỗi xong thả ngay, nhân đạo ghê" |
| Variable named `x`, `y`, `temp`, `data`, `foo`, `bar` | "Tên biến bí ẩn như mật mã CIA" |
| Comment `// TODO` or `// FIXME` | "TODO mà không làm — biến thành NEVERDO" |
| Commented-out code block | "Code chết mà vẫn để trong tủ lạnh" |
| Magic numbers (e.g. `if (status === 42)`) | "Con số huyền thoại từ đâu rơi xuống?" |
| `any` type (TypeScript) | "any là lối thoát của kẻ lười" |
| No error handling | "YOLO-driven development" |
| Duplicate code blocks | "Copy-paste engineer detected" |

### Step 3: Select Roast Templates

Based on detected patterns, select from the **Roast Template Library**:

```
VARIABLE_ROASTS = [
    "`{var_name}` — đặt tên kiểu này chắc chú định làm CIA agent hả? Bí mật quá! 🕵️",
    "{var_name}? Nghe như tên một bài hát Bolero vậy — cũ mà không ai hiểu",
]

FUNCTION_LENGTH_ROASTS = [
    "Function dài {lines} dòng — dài hơn cả đơn ly hôn. Tách ra đi chú!",
    "{lines} dòng code trong một function. Chú đang viết tiểu thuyết hay function vậy? 📖",
]

CONSOLE_LOG_ROASTS = [
    "console.log ở khắp nơi như tờ rơi quảng cáo. Production cũng để à? 😱",
    "Nhiều console.log thế này, chú định debug hay viết nhật ký? 📔",
]
```

### Step 4: Compose Roast

1. **Opening**: Punny one-liner about the code (~1-2 sentences)
2. **Body**: 2-4 pattern-specific roasts, most savage first
3. **Closer**: One genuine tip, wrapped in sarcasm
4. **Verdict**: Roast intensity score + emoji verdict

### Step 5: Output

Return structured roast:
```json
{
  "roast": "full roast text with emojis",
  "intensity": "🔥🔥🔥",
  "patterns_found": ["var_usage", "long_function"],
  "tip": "genuine advice hidden in sarcasm",
  "score": 7.5
}
```

## Example

**Input**:
```javascript
var x = 10;
function doStuff() {
  console.log("here");
  // TODO: fix later
  for(var i=0; i<100; i++) { x = x + i; }
}
```

**Output**:
> Ôi trời ơi, 5 dòng code mà gây ra 4 tội danh — chú là bậc thầy tối ưu tội lỗi đấy! 🔥
> 
> `var x` — đặt tên biến bí ẩn như mật danh CIA, mà còn dùng `var` như đang code từ thời Internet Explorer nữa chứ 🦖
> 
> `console.log("here")` — "here" là đâu vậy chú? Gửi Google Maps tọa độ đi, em còn biết đường! 🗺️
> 
> `// TODO: fix later` — "later" trong ngành mình đồng nghĩa với "never" nhé 🤡
> 
> 💡 *Mẹo chân thành:* Đổi `var` thành `let/const`, xóa console.log trước khi push, và nếu có TODO thì ghi ticket hẳn hoi nha chú!
> 
> **Verdict: 🔥🔥🔥 SPICY — Code này mà ra production là có án mạng**

## GitHub URL Handling

For GitHub URLs:
1. Convert `github.com/user/repo/blob/branch/path` → `raw.githubusercontent.com/user/repo/branch/path`
2. Fetch with httpx/requests
3. If it's a repo URL (no file path), pick a random file from the repo for roasting
4. If it's a large file (>1000 lines), roast only the first 200 lines with a note: "Tôi không đọc hết vì… tôi sợ"
