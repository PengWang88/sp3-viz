# SP3 示例数据

将 SP3 精密星历文件放在此目录，并把文件路径传给 `src/main.py` 或 `SP3Parser.parse()`。

## 数据来源

- IGS 数据中心: https://igs.org/
- CODE: https://www.aiub.unibe.ch/
- GFZ: https://www.gfz-potsdam.de/

## 文件命名示例

- `igs20250.sp3` - IGS 快速星历
- `igl20250.sp3` - IGS 最终星历
- `COD20250.sp3` - CODE 星历

## 注意事项

- 解析器读取 SP3 的 `P` 记录（位置与钟差）；不区分 SP3-a/b/c 版本，也不解析 `V` 速度记录与 sigma 精度估计，详见根目录 [README](../README.md) 的「SP3 格式支持边界」。
- `--system` 支持 GPS、GLONASS、BeiDou、Galileo、QZSS 五个选项，其中 BeiDou / Galileo 的过滤当前存在大小写映射问题（实测会返回全部卫星），详见 README 的「已知限制与后续改进」。
- `data/example.sp3` 是**合成的演示文件**：坐标与钟差为占位数值，仅用于验证解析流程与命令行用法，不代表真实轨道或钟差，不能用于精度分析。真实星历文件不会提交到仓库（见 `.gitignore`）。
