# 用 retro-data 查询研究日可得的数据

使用已连接的只读 retro-data MCP。先查看客户端公布的工具和参数，再用 `get_service_health`（`{}`）确认服务和数据库状态。下表中的日期与代码仅示范参数，实际调用时换成研究对象。未连接、市场未覆盖或数据缺失时，直接从发行人、交易所或监管机构取得原始披露，从有日期的可靠行情源核对价格。仍缺现价时可估值，暂缓关于现价回报的结论。

| 所需资料 | 工具与参数示例 | 取回后核对 |
| --- | --- | --- |
| 确认证券身份 | `search_instruments` · `{"q":"AAPL","market":"us_equity"}` | 核对发行人、市场、币种及股类，记录内部 ID 和 `canonical_symbol`。只接受 symbol 的基本面与财报工具还须核对返回的市场。 |
| 已申报财务报告 | `list_financial_reports` · `{"symbol":"AAPL","filed_before":"2025-06-30"}` | 按 `filed_date` 截至指定日（含），用 `form`、`report_date`、`accession_number` 区分年报、季报和修订。用原始报告和附注核对结构化字段。 |
| 基本面快照 | `get_fundamentals` · `{"symbol":"AAPL","as_of":"2025-06-30"}` | 返回截至该日 UTC 日末已观测的最近快照，保留 `observed_at`、`snapshot_date`。跨年度序列使用逐期财报。 |
| 指定日的收盘价 | `get_ohlcv_bars` · `{"symbol":"AAPL","market":"us_equity","timeframe":"1d","adjustment":"raw","start_date":"2025-06-23","end_date":"2025-06-30"}` | `bars` 按时间升序。取不晚于截止日的最后一个有效收盘价，同时记交易日、币种、来源。遇休市、停牌或缺数时核对交易日历与覆盖期，注明实际价格日期。 |
| 本次研究的最新入库日线 | `get_latest_ohlcv` · `{"market":"us_equity","symbols":["AAPL"],"timeframe":"1d","adjustment":"raw"}` | 逐个检查 `items` 中的错误、空 `bar` 和交易日。最近入库价可能滞后，先核对目标市场最近收盘日，再称为现价。历史研究走指定日查询。 |

结果分页时，保持筛选条件及代码顺序，以 `next_offset` 作为下一次的 `offset`，直至为空或覆盖所需期间。查询结果为空、字段为空或报错时记录缺口。零值须有原始记录支持。

财报期间结束日与公开披露日分别记录。历史时点还原时核对原始披露时刻、修订版本和市场时区；模拟当时使用该数据库能读到什么时，再核对 `available_at` 与 `observed_at`。使用某日收盘价判断当时可做的决策时，剔除收盘后才公布的信息。分拆、换股、存托凭证比例或币种转换涉及每股口径时，先把股数、价值与报价换到同一基础。
