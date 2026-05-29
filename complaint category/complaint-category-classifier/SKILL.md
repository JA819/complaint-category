---
name: complaint-category-classifier
description: 对投诉文档中的表格数据进行逐行分类，输出第一层级和第二层级，并导出为 XLSX 文件。适用于银行投诉分类、复核和批处理场景。
metadata:
  source_dsl: 投诉分类(正确需求).yml
  domain: bank-complaint-classification
  output: xlsx
---

# Complaint Category Classifier

本技能用于把投诉类文档中的表格记录自动归类为第一层级和第二层级标签，并生成可交付的 XLSX 文件。

## 使用场景

- 用户提供投诉明细文档，要求自动分类。
- 用户希望把投诉处理情况和投诉内容映射到统一分类标准。
- 用户需要分类后直接导出 Excel 文件用于复核或上报。

## 输入与输出

### 输入

- document: 文件类型，必填。

### 输出

- files: 导出的 XLSX 文件数组。

## 工作流程

1. 提取输入文件文本。
2. 执行行分割，生成逐行可迭代数据。
3. 在迭代中对每一行调用分类模型。
4. 清洗迭代返回文本，保留分类结果。
5. 将分类结果合并回原表，新增第一层级分类和第二层级分类列。
6. 将最终 markdown 表格转换为 XLSX 文件并输出。

工作流细节见 [references/workflow_spec.md](references/workflow_spec.md)。

## 执行规则

分类判断与输出约束必须严格遵循 [references/classification_rules.md](references/classification_rules.md)。

## 脚本资源

- 行拆分脚本：用于把提取后的 markdown 表格转为逐行迭代输入，见 [scripts/split_rows.py](scripts/split_rows.py)。
- 迭代结果清洗脚本：用于规范单行分类结果文本，见 [scripts/normalize_iteration_output.py](scripts/normalize_iteration_output.py)。
- 结果合并脚本：用于回填分类列并处理日期格式，见 [scripts/merge_and_format_table.py](scripts/merge_and_format_table.py)。

## 使用指引

1. 确保输入文档可被正确提取为表格文本。
2. 执行时按行处理，不可跨行混合判断。
3. 若分类不确定，优先按参考规则中的涉及业务类型进行最相近匹配。
4. 输出必须保持第一层级与第二层级成对出现。
