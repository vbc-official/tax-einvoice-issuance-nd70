#!/usr/bin/env python3
"""Python runner and input validator for tax-einvoice-issuance-nd70."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "031",
  "slug": "tax-einvoice-issuance-nd70",
  "title": "Kiểm soát thời điểm lập Hóa đơn điện tử chuẩn Nghị định 70/2025/NĐ-CP",
  "description": "Kiểm soát đúng thời điểm lập hóa đơn điện tử (HĐĐT), nội dung bắt buộc trên hóa đơn, hóa đơn khởi tạo từ máy tính tiền và xuất hóa đơn xuất khẩu theo Nghị định 70/2025/NĐ-CP (sửa đổi NĐ 123/2020).",
  "category": "Thuế & Kế toán Doanh nghiệp 2026",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Loại hình giao dịch",
      "detail": "Bán hàng hóa thông thường, cung cấp dịch vụ, xây dựng lắp đặt, chuyển nhượng BĐS, xuất khẩu hay bán lẻ."
    },
    {
      "field": "Chứng từ giao nhận / nghiệm thu",
      "detail": "Phiếu xuất kho, biên bản bàn giao, biên bản nghiệm thu hoàn thành khối lượng, tờ khai hải quan."
    },
    {
      "field": "Lịch thu tiền tạm ứng",
      "detail": "Ngày nhận tiền đặt cọc hoặc thu tiền trước khi cung cấp dịch vụ (đối với dịch vụ phải lập HĐ khi thu tiền)."
    },
    {
      "field": "Hệ thống phần mềm HĐĐT",
      "detail": "Giải pháp HĐĐT đang dùng, có tích hợp máy tính tiền hay ký số theo lô hay không."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Xác định đúng thời điểm lập HĐĐT theo từng loại giao dịch",
      "actions": [
        "Bán hàng hóa: thời điểm chuyển giao quyền sở hữu hoặc quyền sử dụng hàng hóa, không phân biệt đã thu tiền hay chưa.",
        "Cung cấp dịch vụ: thời điểm hoàn thành việc cung cấp dịch vụ hoặc thời điểm lập hóa đơn nếu thu tiền trước/trong khi cung cấp dịch vụ (trừ tiền đặt cọc đảm bảo thực hiện hợp đồng không phải lập HĐ)."
      ]
    },
    {
      "stepTitle": "Áp dụng quy định mới cho hàng xuất khẩu và giao dịch đặc thù",
      "actions": [
        "Hàng hóa xuất khẩu: xác định thời điểm lập HĐĐT thương mại điện tử theo quy định mới tại NĐ 70/2025/NĐ-CP (không chậm hơn ngày làm việc tiếp theo kể từ ngày hàng hóa được thông quan).",
        "Xây dựng, lắp đặt: thời điểm nghiệm thu, bàn giao công trình, hạng mục công trình hoặc khối lượng xây dựng hoàn thành."
      ]
    },
    {
      "stepTitle": "Kiểm tra điều kiện áp dụng HĐĐT khởi tạo từ máy tính tiền",
      "actions": [
        "Xác định doanh nghiệp hoặc hộ kinh doanh có thuộc nhóm bán lẻ, ăn uống, khách sạn, vận tải hành khách, giải trí bắt buộc dùng máy tính tiền kết nối cơ quan thuế hay không.",
        "Đảm bảo hóa đơn máy tính tiền có mã của cơ quan thuế theo dải ký tự quy định và chuyển dữ liệu đúng hạn trong ngày."
      ]
    },
    {
      "stepTitle": "Kiểm tra quy tắc ký số và ngày lập hóa đơn",
      "actions": [
        "Kiểm soát chênh lệch giữa ngày lập và ngày ký số: thời điểm khai thuế là ngày lập hóa đơn (hoặc xử lý theo quy tắc ngày ký nếu phát sinh lệch ngày).",
        "Không xuất gộp hóa đơn cuối tháng cho các giao dịch bán lẻ thông thường nếu không thuộc trường hợp đặc thù được phép xuất bảng kê."
      ]
    },
    {
      "stepTitle": "Rà soát thông tin người mua và mã số định danh",
      "actions": [
        "Cập nhật mã số thuế/số định danh cá nhân (CCCD) của người mua khi người mua yêu cầu hoặc theo quy định mới của NĐ 70/2025/NĐ-CP.",
        "Lưu trữ đồng bộ XML, PDF và chứng từ giao nhận đi kèm để chứng minh đúng thời điểm chuyển giao."
      ]
    }
  ],
  "rules": [
    "HĐĐT bán hàng hóa: lập tại thời điểm chuyển giao quyền sở hữu/sử dụng (căn cứ Phiếu xuất kho/Biên bản giao hàng).",
    "HĐĐT cung cấp dịch vụ: lập tại thời điểm hoàn thành dịch vụ hoặc thời điểm thu tiền (nếu thu tiền trước/trong khi cung cấp).",
    "HĐĐT xuất khẩu theo NĐ 70/2025/NĐ-CP: lập chậm nhất không quá ngày làm việc tiếp theo kể từ ngày thông quan."
  ],
  "pitfalls": [
    "Dồn toàn bộ phiếu giao hàng trong tháng để xuất một hóa đơn tổng vào ngày cuối tháng dẫn đến phạt hành vi lập hóa đơn không đúng thời điểm.",
    "Thu tiền trước của hợp đồng dịch vụ nhưng đợi nghiệm thu cuối kỳ mới xuất hóa đơn.",
    "Xuất hóa đơn nhưng quên ký số ngay trong ngày, làm lệch ngày lập và ngày ký số sang kỳ kê khai khác."
  ],
  "checklist": [
    "Ma trận quy định thời điểm xuất HĐĐT cho từng luồng doanh thu của doanh nghiệp.",
    "Checklist kiểm tra nội dung bắt buộc trên HĐĐT chuẩn Nghị định 70/2025/NĐ-CP.",
    "Quy trình xử lý đối với khoản tiền đặt cọc vs tiền trả trước dịch vụ.",
    "Báo cáo kiểm soát độ trễ giữa ngày giao hàng/nghiệm thu và ngày lập HĐĐT."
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


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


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
