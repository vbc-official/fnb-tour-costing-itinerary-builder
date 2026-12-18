#!/usr/bin/env python3
"""Python runner and input validator for fnb-tour-costing-itinerary-builder."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "317",
  "slug": "fnb-tour-costing-itinerary-builder",
  "title": "Thiết kế lịch trình Tour và bảng tính giá thành đoàn du lịch (Tour Costing)",
  "description": "Xây dựng lịch trình tour du lịch khoa học, hợp lý về cung đường và thời gian, đồng thời lập bảng tính giá thành chi tiết (Tour Costing Sheet) tách bạch chi phí cố định (Fixed Cost) và biến đổi (Variable Cost) theo từng mốc số lượng khách (Pax).",
  "category": "F&B, Nhà hàng, Khách sạn & Du lịch",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Tuyến điểm & thời lượng",
      "detail": "Điểm khởi hành, các điểm tham quan, số ngày số đêm (ví dụ 3N2Đ, 4N3Đ) và thời gian di chuyển thực tế."
    },
    {
      "field": "Tiêu chuẩn dịch vụ",
      "detail": "Hạng khách sạn (3/4/5 sao), loại xe vận chuyển (16/29/45 chỗ), định mức bữa ăn (số tiền/suất) và vé máy bay/tàu."
    },
    {
      "field": "Bảng giá nhà cung cấp (Land/Air)",
      "detail": "Báo giá Net từ khách sạn, nhà xe, nhà hàng, vé thắng cảnh, hướng dẫn viên (công tác phí + ngủ nghỉ) và bảo hiểm."
    },
    {
      "field": "Biên lợi nhuận & hoa hồng mục tiêu",
      "detail": "Tỷ lệ lợi nhuận gộp mong muốn (thường 12-20% tùy tour nội địa/quốc tế) và hoa hồng cho đại lý/sales (nếu có)."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Thiết kế lịch trình logic theo cung đường và nhịp độ trải nghiệm",
      "actions": [
        "Sắp xếp tuyến điểm theo vòng tròn hoặc một chiều hợp lý, tính toán chính xác thời gian di chuyển thực tế trên đường, giờ nhận/trả phòng khách sạn và giờ đóng cửa của điểm tham quan.",
        "Cân bằng giữa điểm tham quan văn hóa/thiên nhiên, thời gian nghỉ ngơi, trải nghiệm ẩm thực địa phương và điểm dừng chân (không nhồi nhét quá 3-4 điểm nặng trong 1 ngày)."
      ]
    },
    {
      "stepTitle": "Bóc tách chi phí cố định toàn đoàn (Shared/Fixed Costs)",
      "actions": [
        "Liệt kê toàn bộ chi phí không thay đổi theo từng đầu khách trong cùng một cỡ xe: Tiền thuê xe du lịch (gồm xăng dầu, cầu đường, bến bãi), Công tác phí Hướng dẫn viên, Tiền phòng/ăn của HDV & Tài xế (nếu không được FOC), Phí tổ chức/MC/Teambuilding (nếu có).",
        "Chia tổng chi phí cố định cho từng mốc số lượng khách dự kiến (ví dụ: 10, 15, 20, 25, 35 khách) để ra Fixed Cost per Pax."
      ]
    },
    {
      "stepTitle": "Bóc tách chi phí biến đổi trên mỗi khách (Per-Pax Variable Costs)",
      "actions": [
        "Tính chi tiết cho 1 khách: Tiền phòng khách sạn (chia đôi nếu ở ghép 2 người/phòng + tính phụ thu phòng đơn Single Supplement), Các bữa ăn chính/phụ, Vé tham quan thắng cảnh, Nước uống/khăn lạnh/mũ du lịch, Bảo hiểm du lịch và Vé máy bay/tàu.",
        "Kiểm tra chính sách miễn phí (FOC) của khách sạn/nhà hàng (ví dụ: đoàn từ 15 khách trở lên được miễn phí 01 phòng/suất cho HDV hoặc trưởng đoàn) để khấu trừ vào chi phí."
      ]
    },
    {
      "stepTitle": "Cộng biên lợi nhuận, thuế và thiết lập bảng giá theo bậc số lượng khách",
      "actions": [
        "Tính Tổng giá vốn/khách (Total Cost per Pax = Fixed Cost/Pax + Variable Cost/Pax) cho từng mốc đoàn.",
        "Áp dụng công thức Markup hoặc Gross Margin để ra Giá bán niêm yết cho từng mốc đoàn, kèm giá trẻ em (theo độ tuổi/chiều cao quy định của hãng bay & điểm tham quan) và phụ thu phòng đơn."
      ]
    },
    {
      "stepTitle": "Kiểm tra điều khoản loại trừ, phụ thu và lập bảng dự phòng rủi ro",
      "actions": [
        "Ghi rõ danh mục 'Giá tour bao gồm' và 'Giá tour không bao gồm' (VAT, tiền tip HDV/tài xế, chi phí cá nhân, phụ thu lễ Tết) ngay dưới lịch trình.",
        "Dự phòng biến động giá vé máy bay (chưa xuất vé ngay thì ghi rõ giá tour có thể thay đổi theo thời điểm xuất vé) và điều kiện hủy/hoãn tour."
      ]
    }
  ],
  "rules": [
    "Giá thành 1 khách (Cost per Pax) = (Tổng chi phí cố định cả đoàn / Số khách trả tiền) + Tổng chi phí biến đổi của 1 khách.",
    "Giá bán tour (Selling Price) = Giá thành 1 khách / (1 - % Biên lợi nhuận mục tiêu - % Hoa hồng đại lý).",
    "Phụ thu phòng đơn (Single Supplement) = Giá 1 đêm phòng khách sạn / 2 x Số đêm (tức phần chi phí nửa phòng còn lại mà khách ở 1 mình phải trả thêm)."
  ],
  "pitfalls": [
    "Quên tính chi phí ăn, ngủ của Hướng dẫn viên và Tài xế hoặc quên tính vé phà/cầu đường/bến bãi vào chi phí cố định.",
    "Tính sai giá phòng khách sạn khi đoàn có số lượng khách lẻ (ví dụ 15 khách thì có 7 phòng đôi và 1 phòng lẻ hoặc phòng 3), dẫn đến hụt tiền phòng.",
    "Báo giá tour trọn gói đã bao gồm vé máy bay theo giá ước lượng nhưng không ghi chú thời hạn giữ chỗ, đến khi khách chốt cọc thì giá vé bay đã tăng gấp đôi."
  ],
  "checklist": [
    "Văn bản Lịch trình Tour chi tiết theo từng ngày (Sáng/Trưa/Tối) kèm thời lượng di chuyển và điểm nhấn trải nghiệm.",
    "Bảng tính Tour Costing tự động theo các mốc Pax (10 - 15 - 20 - 30 - 40 khách) tách rõ Fixed Cost và Variable Cost.",
    "Bảng chính sách giá Trẻ em, Phụ thu phòng đơn, Phụ thu khách nước ngoài (nếu có) và Chính sách hoàn/hủy.",
    "Danh mục kiểm tra Dịch vụ Bao gồm & Không bao gồm chuẩn pháp lý Hợp đồng lữ hành."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
