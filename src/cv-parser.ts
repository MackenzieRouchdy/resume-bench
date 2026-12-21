import fs from "node:fs";
import path from "node:path";
import { createRequire } from "node:module";

const require = createRequire(import.meta.url);

export async function parseCvBuffer(
  buffer: Buffer,
  filename: string
): Promise<string> {
  const ext = path.extname(filename).toLowerCase();
  if (ext === ".pdf") {
    const pdfParse = require("pdf-parse") as (
      data: Buffer
    ) => Promise<{ text: string }>;
    const parsed = await pdfParse(buffer);
    const cleaned = parsed.text
      .replace(/\r\n/g, "\n")
      .replace(/\n{3,}/g, "\n\n")
      .trim();
    if (!cleaned || cleaned.length < 100) {
      throw new Error(
        "Could not extract readable text from PDF (it may be a scanned image)."
      );
    }
    return cleaned;
  }

  return buffer.toString("utf-8").trim();
}

export async function loadCvFile(filePath: string): Promise<string> {
  const resolved = path.resolve(filePath);
  if (!fs.existsSync(resolved)) {
    throw new Error(`CV file not found: ${resolved}`);
  }
  const buffer = fs.readFileSync(resolved);
  return parseCvBuffer(buffer, resolved);
}
