import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
