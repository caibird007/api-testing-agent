---
name: postman-to-pytest
description: 根据 Postman collection JSON 自动生成 pytest 测试脚本。当用户提到 postman、collection、pytest 相关的生成任务时使用此 skill
---
# Postman Collection to Pytest Skill

当用户提供了一个 Postman collection JSON 文件时：
1. 读取 JSON，解析出所有 item 的 name、method、url、headers、body
2. 生成对应的 pytest 测试函数，每个 item 一个 def test_xxx
3. 用 requests 库发请求
4. 输出到指定路径

错误处理：
- 如果 JSON 格式无效：输出"无法解析 postman collection，请检查格式"
- 如果 request 缺少 url：跳过该 item 并警告
