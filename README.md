# Blender AI Cinema Kit — Score Before Render (`≥ 90/100`)

![Blender 3D Pre-Viz vs Higgsfield 2K Render](assets/blender_vs_higgsfield_preview.jpg)

[![Website](https://img.shields.io/badge/Website-toilatung.com-F59E0B?style=flat-square)](https://toilatung.com)
[![YouTube](https://img.shields.io/badge/YouTube-@toilatungAI-EF4444?style=flat-square)](https://youtube.com/@toilatungAI)
[![Higgsfield AI](https://img.shields.io/badge/Try%20Higgsfield%20AI-2K%20%26%20Video-D1FE17?style=flat-square&logoColor=black)](https://higgsfield.ai?fpr=tung-5a188c)
[![License: MIT](https://img.shields.io/badge/License-MIT-494CFF?style=flat-square)](LICENSE)

Bộ khung quy trình sản xuất ảnh & video AI chuẩn điện ảnh theo nguyên tắc **"Không để AI render mù — Chấm điểm Blender ≥ 90/100 trước khi chạy AI"** do **Nguyễn Thanh Tùng ([toilatung.com](https://toilatung.com))** xây dựng và chia sẻ công khai từ tập video thực chiến trên kênh YouTube **[@toilatungAI](https://youtube.com/@toilatungAI)**.

![2-Stage Workflow: Antigravity -> Blender -> Higgsfield MCP -> Codex Astra](assets/workflow_4tools_strip.png)

---

## Kiến trúc 2 Chặng Thực Tế

```mermaid
flowchart LR
  A["Chặng 1: Antigravity + Blender 5.3<br/>Dựng 14 thiết bị & 10 góc máy 1:1"] --> B["Blender Score Gate<br/>Đạt >= 90/100 mới đi tiếp"]
  B -- Trượt (<90) --> A
  B -- Đạt (>=90) --> C["Antigravity + Higgsfield MCP<br/>nano_banana_3 (2K) + Veo 3.1 / Seedance 2.0"]
  C --> D["Image QA Gate<br/>Khóa 5 Hard Locks + Retake lỗi"]
  D --> E["Chặng 2: Bàn giao ChatGPT Codex<br/>Đọc footage + Cut-List + Master -14 LUFS"]
  E --> F["Human Gate<br/>Con người duyệt cuối trước xuất bản"]
```

- **Chặng 1 — Tiền kỳ & Sản xuất tài sản (Antigravity + Blender 5.3 + Higgsfield MCP):** Khóa góc máy 3D, chấm điểm qua `RUBRIC.md`, áp dụng 5 luật khóa cứng (`docs/5_HARD_LOCKS_STYLE_BIBLE.md`), kiểm duyệt ảnh tĩnh rồi mới tạo chuyển động video.
- **Chặng 2 — Phân tích & Dựng Hậu Kỳ (ChatGPT Codex):** Tiếp nhận bộ tài sản + footage quay thật (giọng điện thoại làm Primary Audio, xóa 100% tiếng màn hình `-an`), bóc băng word-level, trình Cut-List chờ duyệt, dựng bản master `16:9` đạt `−14 LUFS` và chạy QA hình học offline.

---

## Cấu trúc bộ Kit

| Thư mục / Tệp | Chức năng |
|---|---|
| [`AGENTS.md`](AGENTS.md) | Quy chuẩn vận hành 2 chặng & luật chống rò rỉ bí mật cho AI Agent |
| [`RUBRIC.md`](RUBRIC.md) | Bảng chấm điểm **Blender Score Gate (100 điểm — Ngưỡng duyệt ≥ 90)** |
| [`TASK_CONTRACT_TEMPLATE.md`](TASK_CONTRACT_TEMPLATE.md) | Mẫu hợp đồng giao việc, SLA, giới hạn credit & Stop Rule (`Max Retries = 3`) |
| [`docs/5_HARD_LOCKS_STYLE_BIBLE.md`](docs/5_HARD_LOCKS_STYLE_BIBLE.md) | 5 luật khóa cứng chống 5 lỗi AI render mù (đồng hồ, ghế, loa, áo, màn hình) |
| [`docs/YOUTUBE_END_SCREEN_SAFE_ZONE.md`](docs/YOUTUBE_END_SCREEN_SAFE_ZONE.md) | Tọa độ chuẩn 1920×1080 cho YouTube Info Card & End Screen |
| [`examples/shotlist_manifest.example.json`](examples/shotlist_manifest.example.json) | Mẫu manifest tọa độ camera, lens & vùng đặt chữ từ Blender |
| [`examples/cut_list_approval.example.md`](examples/cut_list_approval.example.md) | Mẫu bảng Cut-List chờ duyệt (Human Gate) trước khi cắt video |
| [`scripts/qa_frame_geometry.py`](scripts/qa_frame_geometry.py) | Kiểm định hình học & vùng an toàn offline (0 token) |
| [`scripts/remap_srt_from_timeline.py`](scripts/remap_srt_from_timeline.py) | Ánh xạ phụ đề `.srt` chính xác theo timeline cắt ghép |

---

## Bắt đầu nhanh (3 bước)

1. **Clone bộ kit:**
   ```bash
   git clone https://github.com/toilatungai-ui/blender-ai-cinema-kit.git
   cd blender-ai-cinema-kit
   cp .env.example .env
   ```
2. **Nạp `AGENTS.md` và `RUBRIC.md`** vào AI Agent của bạn (Antigravity / Claude Code / ChatGPT Codex) trước khi bắt đầu dựng bối cảnh Blender.
3. **Chạy kiểm định QA offline** trước khi xuất bản:
   ```bash
   python3 scripts/qa_frame_geometry.py --help
   python3 scripts/remap_srt_from_timeline.py --help
   ```

---

## Tài nguyên & Hệ sinh thái Tôi Là Tùng

- **Website & Kho bài viết chuyên sâu về AI Systems:** [toilatung.com](https://toilatung.com) · [toilatung.com/blog](https://toilatung.com/blog)
- **Bài viết liên quan:** [ChatGPT Skydive làm được gì? Tự điều khiển Mac & 3 tầng phanh OPC](https://toilatung.com/blog/chatgpt-skydive-lam-duoc-gi-dieu-khien-mac-va-3-tang-phanh-opc)
- **Kênh YouTube thực chiến:** [@toilatungAI](https://youtube.com/@toilatungAI)
  - Video hướng dẫn đầy đủ (12 phút): [Giao AI Agent Dựng Video 12 Phút: Blender + Higgsfield MCP + ChatGPT Codex Astra](https://youtu.be/ItnIdqzHvW0)
  - Video tiền đề (cách cài & chạy Higgsfield MCP): [Trong Phim Không Phải Tôi (Claude + Higgsfield MCP)](https://youtu.be/StV4H1ivAps)
- **Trải nghiệm Higgsfield AI** *(Link giới thiệu ủng hộ kênh, không tăng chi phí của bạn)*: [higgsfield.ai](https://higgsfield.ai?fpr=tung-5a188c)
- **Liên hệ hợp tác / Sponsor / Media Kit:** `toilatungai@gmail.com`

---

## Giấy phép

Phát hành theo giấy phép **MIT** — xem chi tiết tại [`LICENSE`](LICENSE). Nếu bộ kit giúp ích cho quy trình làm ảnh/video AI của bạn, hãy tặng **1 Star ⭐** để ủng hộ kênh nhé!
