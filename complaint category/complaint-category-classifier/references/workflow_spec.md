# DSL 工作流说明

## 流程概览
1. 开始节点接收 document 文件输入。
2. 文档提取器提取文本。
3. 行分割代码节点将首个 markdown 块转换为可迭代行数组。
4. 迭代节点逐行调用 LLM 分类。
5. 迭代内代码节点清洗 LLM 文本输出。
6. 汇总代码节点将分类结果回填到表格并标准化日期。
7. Markdown 转 XLSX 工具导出结果文件。
8. 结束节点返回 files。

## 关键节点
- Start: 输入变量为 document，类型 file，required=true。
- Document Extractor: 从 document 提取 text。
- Code(行分割): 输出 result 为 array[string]。
- Iteration: 输入 array[string]，输出 array[string]。
- LLM: 使用 context=item 进行逐行分类。
- Code(代码执行3): 规整 LLM 输出文本。
- Code(代码执行2): 合并分类与原表，输出 markdown。
- Tool(md_to_xlsx): md_text=上一步结果，输出 files。
- End: 输出 files。

## 依赖
- langgenius/openai_api_compatible
- bowenliang123/md_exporter
