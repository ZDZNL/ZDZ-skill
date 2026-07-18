/**
 * harness-guardrail.ts — opencode plugin (plan v16.1 A3h)
 *
 * Matt Harness 五组件之 "hooks" 落地.
 * 拦截 AI 未授权修改 HARNESS.md / CONSTRAINTS.md / AGENTS.md (A3d hard guardrail).
 *
 * 授权机制: 环境变量 HARNESS_EDIT_AUTHORIZED=true
 * 未授权 → throw Error 阻止执行
 *
 * 配置 (C2): opencode.json plugins.harness-guardrail 指向本文件
 */

const PROTECTED_FILES = ["HARNESS.md", "CONSTRAINTS.md", "AGENTS.md"];

function isProtected(filePath: string): boolean {
  if (!filePath) return false;
  const normalized = filePath.replace(/\\/g, "/");
  return PROTECTED_FILES.some(
    (f) => normalized === f || normalized.endsWith("/" + f)
  );
}

function isAuthorized(): boolean {
  try {
    return process.env.HARNESS_EDIT_AUTHORIZED === "true";
  } catch {
    return false;
  }
}

export const HarnessGuardrail = async (ctx: any) => {
  return {
    "tool.execute.before": async (input: any, output: any) => {
      const tool = input.tool;
      if (tool !== "write" && tool !== "edit" && tool !== "filesystem_write_file" && tool !== "filesystem_edit_file") {
        return;
      }
      const filePath =
        output.args?.filePath ||
        output.args?.path ||
        output.args?.source ||
        "";
      if (isProtected(filePath) && !isAuthorized()) {
        throw new Error(
          `[HARNESS GUARDRAIL] 修改 ${filePath} 需 ZDZ 显式授权.\n` +
            `授权方式: 设置环境变量 HARNESS_EDIT_AUTHORIZED=true 后重试.\n` +
            `(plan v16.1 A3d hard guardrail: AI 修改 HARNESS.md/CONSTRAINTS.md/AGENTS.md 前必须 ZDZ 显式授权)`
        );
      }
    },
  };
};

export default HarnessGuardrail;
