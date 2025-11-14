
- [下载Qlib数据](#下载Qlib数据)
  - [下载中国数据](#下载中国数据)
  - [下载美国数据](#下载美国数据)
  - [下载中国简单数据](#下载中国简单数据)
  - [帮助](#帮助)
- [在Qlib中使用](#在Qlib中使用)
  - [美国数据](#美国数据)
  - [中国数据](#中国数据)


## 下载Qlib数据


### 下载中国数据

```bash
# 日频数据
python get_data.py qlib_data --target_dir ~/.qlib/qlib_data/cn_data --region cn

# 1分钟数据（运行非高频策略时可选）
python get_data.py qlib_data --target_dir ~/.qlib/qlib_data/cn_data_1min --region cn --interval 1min
```

### 下载美国数据


```bash
python get_data.py qlib_data --target_dir ~/.qlib/qlib_data/us_data --region us
```

### 下载中国简单数据

```bash
python get_data.py qlib_data --name qlib_data_simple --target_dir ~/.qlib/qlib_data/cn_data --region cn
```

### 帮助

```bash
python get_data.py qlib_data --help
```

## 在Qlib中使用
> 更多信息: https://qlib.readthedocs.io/en/latest/start/initialization.html


### 美国数据

> 需要先下载数据: [下载美国数据](#下载美国数据)

```python
import qlib
from qlib.config import REG_US
provider_uri = "~/.qlib/qlib_data/us_data"  # target_dir
qlib.init(provider_uri=provider_uri, region=REG_US)
```

### 中国数据

> 需要先下载数据: [下载中国数据](#下载中国数据)

```python
import qlib
from qlib.constant import REG_CN

provider_uri = "~/.qlib/qlib_data/cn_data"  # target_dir
qlib.init(provider_uri=provider_uri, region=REG_CN)
```

## 使用众包数据
还有一个[qlib数据的众包版本](data_collector/crowd_source/README.md): https://github.com/chenditc/investment_data/releases
```bash
wget https://github.com/chenditc/investment_data/releases/latest/download/qlib_bin.tar.gz
tar -zxvf qlib_bin.tar.gz -C ~/.qlib/qlib_data/cn_data --strip-components=2
```
