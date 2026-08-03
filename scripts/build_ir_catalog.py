from __future__ import annotations

from pathlib import Path
import sys

PROJECT_ROOT =Path (__file__ ).resolve ().parents [1 ]
if str (PROJECT_ROOT )not in sys .path :
    sys .path .insert (0 ,str (PROJECT_ROOT ))

from core.catalog_repository import CatalogRepository


CATEGORIES = [
    "最近启动",
    "我的收藏",
    "现场处置",
    "信息采集",
    "进程与启动项",
    "网络分析",
    "日志分析",
    "Windows痕迹取证",
    "内存取证",
    "文件与样本分析",
    "Web与内存马排查",
    "Linux应急响应",
    "恢复与加固",
    "辅助工具",
]


def tool(name, category, tool_type, path, description, tags, group):
    return {
        "name": name,
        "category": category,
        "type": tool_type,
        "description": description,
        "weight": 0,
        "path": path,
        "params": "",
        "url": "",
        "tags": tags,
        "group": group,
    }


TOOLS = [
    tool("应急响应综合工具", "现场处置", "GUI应用", "blue_legacy/Tools/BT-Log/Emergency_response_tools/Emergency_response_tools.exe", "Windows 应急响应综合入口，用于快速进入常见排查功能。", ["Windows", "综合排查"], "现场处置"),
    tool("OpenArk", "现场处置", "GUI应用", "response_pack/standalone/OpenArk64.exe", "Windows 反 Rootkit 与系统内核对象调查工具，部分功能需要管理员权限。", ["Rootkit", "内核", "管理员"], "现场处置"),
    tool("火绒剑", "现场处置", "GUI应用", "blue_legacy/Tools/BT-Response/HRSword/HRSword.exe", "进程、启动项、内核与系统行为调查工具，建议以管理员权限运行。", ["进程", "启动项", "管理员"], "现场处置"),
    tool("YDArk", "现场处置", "GUI应用", "blue_legacy/Tools/BT-Response/YDArk_v1.0.2.5_Signed/YDArk_v1.0.2.5_Signed.exe", "Windows 驱动、内核对象与可疑行为排查工具。", ["驱动", "内核"], "现场处置"),

    tool("NoPTrace Collector", "信息采集", "命令行", "response_pack/standalone/noptrace-collector-windows-amd64.exe", "主机现场信息采集器；启动后可能在工具目录写入采集结果。", ["采集", "写盘", "Windows"], "现场采集"),
    tool("GetInfo", "信息采集", "GUI应用", "blue_legacy/Tools/BT-Tools/win_GetInfo/GetInfo.exe", "快速获取 Windows 主机基础信息。", ["系统信息", "Windows"], "现场采集"),
    tool("Coreinfo", "信息采集", "命令行", "response_pack/SysinternalsSuite/Coreinfo64.exe", "查看 CPU、NUMA、虚拟化及硬件拓扑信息。", ["Sysinternals", "硬件"], "Sysinternals"),
    tool("PsInfo", "信息采集", "命令行", "response_pack/SysinternalsSuite/PsInfo64.exe", "查看本机操作系统、补丁、磁盘与运行时间等信息。", ["Sysinternals", "系统信息"], "Sysinternals"),
    {**tool("LogonSessions", "信息采集", "命令行", "response_pack/SysinternalsSuite/logonsessions64.exe", "枚举本机活动登录会话及其安全主体信息。", ["Sysinternals", "登录会话"], "Sysinternals"), "params": "-?"},
    {**tool("PsLoggedOn", "信息采集", "命令行", "response_pack/SysinternalsSuite/PsLoggedon64.exe", "查看本机登录用户及资源共享会话。", ["Sysinternals", "登录用户"], "Sysinternals"), "params": "-?"},

    tool("Autoruns", "进程与启动项", "GUI应用", "response_pack/SysinternalsSuite/Autoruns64.exe", "检查登录项、服务、驱动、计划任务等自动启动位置。", ["Sysinternals", "启动项"], "Sysinternals"),
    tool("Process Explorer", "进程与启动项", "GUI应用", "response_pack/SysinternalsSuite/procexp64.exe", "查看进程树、签名、句柄、DLL 与父子关系。", ["Sysinternals", "进程"], "Sysinternals"),
    tool("Process Monitor", "进程与启动项", "GUI应用", "response_pack/SysinternalsSuite/Procmon64.exe", "实时观察文件、注册表、进程和线程活动。", ["Sysinternals", "行为监控"], "Sysinternals"),
    tool("Process Hacker", "进程与启动项", "GUI应用", "response_pack/ProcessHacker/x64/ProcessHacker.exe", "进程、服务、网络连接与句柄查看器。", ["进程", "服务"], "进程调查"),
    tool("Handle", "进程与启动项", "命令行", "response_pack/SysinternalsSuite/handle64.exe", "列出进程打开的文件与对象句柄。", ["Sysinternals", "句柄"], "Sysinternals"),
    tool("ListDLLs", "进程与启动项", "命令行", "response_pack/SysinternalsSuite/Listdlls64.exe", "列出进程加载的 DLL 及版本信息。", ["Sysinternals", "DLL"], "Sysinternals"),
    {**tool("Autorunsc", "进程与启动项", "命令行", "response_pack/SysinternalsSuite/autorunsc64.exe", "Autoruns 的命令行版本，可将自动启动位置导出为文本或 CSV。", ["Sysinternals", "启动项", "导出"], "Sysinternals"), "params": "-?"},
    {**tool("PipeList", "进程与启动项", "命令行", "response_pack/SysinternalsSuite/pipelist64.exe", "列出本机命名管道，用于发现异常进程间通信线索。", ["Sysinternals", "命名管道"], "Sysinternals"), "params": "-?"},

    tool("Wireshark Portable", "网络分析", "GUI应用", "blue_legacy/Tools/BT-Analysis/Wireshark/WiresharkPortable64.exe", "便携式网络抓包与协议分析工具。", ["抓包", "PCAP", "协议分析"], "网络取证"),
    tool("TCPView", "网络分析", "GUI应用", "response_pack/SysinternalsSuite/tcpview64.exe", "实时查看 TCP/UDP 端点及关联进程。", ["Sysinternals", "网络连接"], "Sysinternals"),
    {**tool("Tcpvcon", "网络分析", "命令行", "response_pack/SysinternalsSuite/tcpvcon64.exe", "TCPView 的命令行版本，可导出 TCP/UDP 端点及关联进程。", ["Sysinternals", "网络连接", "导出"], "Sysinternals"), "params": "-?"},
    tool("PortExpert", "网络分析", "GUI应用", "blue_legacy/Tools/BT-Response/portexpert/portexpert.exe", "按进程查看本机端口与网络连接。", ["端口", "连接"], "网络调查"),
    tool("科来网络分析", "网络分析", "GUI应用", "blue_legacy/Tools/BT-Analysis/csnas_tech/科来网络分析.exe", "网络流量与协议分析工具。", ["流量", "协议分析"], "网络取证"),

    tool("FullEventLogView", "日志分析", "GUI应用", "response_pack/fulleventlogview-x64/FullEventLogView.exe", "聚合查看 Windows 事件日志并进行筛选导出。", ["事件日志", "Windows"], "日志调查"),
    tool("BrowsingHistoryView", "日志分析", "GUI应用", "blue_legacy/Tools/BT-Log/BrowsingHistoryView/BrowsingHistoryView.exe", "统一查看常见浏览器历史记录。", ["浏览器", "历史记录"], "日志调查"),
    tool("LastActivityView", "日志分析", "GUI应用", "response_pack/lastactivityview/LastActivityView.exe", "从多类系统痕迹聚合最近活动时间线。", ["时间线", "活动记录"], "日志调查"),
    tool("EVTX Log Parser", "日志分析", "GUI应用", "blue_legacy/Tools/BT-Log/evtxLogparse1.1/evtxLogparse.exe", "分析 Windows EVTX 事件日志。", ["EVTX", "事件日志"], "日志调查"),
    tool("Windows 日志一键分析", "日志分析", "GUI应用", "blue_legacy/Tools/BT-Log/windows1check/windowslog.exe", "对 Windows 日志进行快速分析和线索提取。", ["Windows", "日志分析"], "日志调查"),
    {**tool("Sysmon", "日志分析", "命令行", "response_pack/SysinternalsSuite/Sysmon64.exe", "默认仅显示帮助；安装或修改 Sysmon 服务必须由用户显式提供参数。", ["Sysinternals", "行为日志", "需配置"], "Sysinternals"), "params": "-?"},
    {**tool("Hayabusa", "日志分析", "命令行", "forensics/hayabusa/hayabusa-3.9.0-win-x64.exe", "基于 Hayabusa 与 Sigma 规则快速分析 Windows EVTX，并生成调查时间线。", ["EVTX", "Sigma", "时间线"], "快速取证"), "params": "-h", "version": "3.9.0", "origin": "Yamato Security 官方 GitHub Release"},
    {**tool("EvtxECmd", "日志分析", "命令行", "forensics/zimmerman/EvtxECmd/EvtxeCmd/EvtxECmd.exe", "批量解析 Windows EVTX 并导出结构化 CSV、JSON 或 XML 结果。", ["EVTX", "Zimmerman", "导出"], "Zimmerman Tools"), "params": "-h", "origin": "Eric Zimmerman Tools 官方 .NET 4 构建"},

    {**tool("MFTECmd", "Windows痕迹取证", "命令行", "forensics/zimmerman/MFTECmd/MFTECmd.exe", "解析 NTFS $MFT、$Boot、$J 和 $SDS 等文件系统取证痕迹。", ["MFT", "NTFS", "时间线"], "Zimmerman Tools"), "params": "-h", "origin": "Eric Zimmerman Tools 官方 .NET 4 构建"},
    {**tool("PECmd", "Windows痕迹取证", "命令行", "forensics/zimmerman/PECmd/PECmd.exe", "解析 Windows Prefetch 文件，提取程序执行与关联文件线索。", ["Prefetch", "执行痕迹"], "Zimmerman Tools"), "params": "-h", "origin": "Eric Zimmerman Tools 官方 .NET 4 构建"},
    {**tool("AmcacheParser", "Windows痕迹取证", "命令行", "forensics/zimmerman/AmcacheParser/AmcacheParser.exe", "解析 Amcache.hve，提取程序、驱动和文件执行相关痕迹。", ["Amcache", "执行痕迹"], "Zimmerman Tools"), "params": "-h", "origin": "Eric Zimmerman Tools 官方 .NET 4 构建"},
    {**tool("AppCompatCacheParser", "Windows痕迹取证", "命令行", "forensics/zimmerman/AppCompatCacheParser/AppCompatCacheParser.exe", "解析 SYSTEM 注册表中的 AppCompatCache/Shimcache 痕迹。", ["Shimcache", "注册表"], "Zimmerman Tools"), "params": "-h", "origin": "Eric Zimmerman Tools 官方 .NET 4 构建"},
    {**tool("RECmd", "Windows痕迹取证", "命令行", "forensics/zimmerman/RECmd/RECmd/RECmd.exe", "解析 Windows 注册表 hive，并支持按批处理定义提取取证键值。", ["注册表", "Hive", "批处理"], "Zimmerman Tools"), "params": "-h", "origin": "Eric Zimmerman Tools 官方 .NET 4 构建"},

    tool("DumpIt x64", "内存取证", "命令行", "response_pack/Comae-Toolkit/x64/DumpIt.exe", "采集物理内存镜像；会写入大型转储文件，通常需要管理员权限和充足磁盘空间。", ["内存镜像", "写盘", "管理员"], "Comae"),
    tool("Dmp2Json x64", "内存取证", "命令行", "response_pack/Comae-Toolkit/x64/Dmp2Json.exe", "将支持的内存转储信息转换为 JSON，启动后按命令行提示使用。", ["内存", "转换"], "Comae"),
    tool("RAMMap", "内存取证", "GUI应用", "response_pack/SysinternalsSuite/RAMMap64.exe", "分析 Windows 物理内存使用构成。", ["Sysinternals", "物理内存"], "Sysinternals"),
    tool("VMMap", "内存取证", "GUI应用", "response_pack/SysinternalsSuite/vmmap64.exe", "查看指定进程的虚拟内存布局。", ["Sysinternals", "进程内存"], "Sysinternals"),
    {**tool("Volatility 3", "内存取证", "命令行", "forensics/volatility3/vol.exe", "离线分析物理内存镜像中的进程、网络、注入、驱动和内核对象。", ["内存镜像", "离线取证", "Volatility"], "内存分析"), "params": "-h", "version": "2.28.0", "origin": "Volatility Foundation 官方 GitHub Release"},

    tool("Sigcheck", "文件与样本分析", "命令行", "response_pack/SysinternalsSuite/sigcheck64.exe", "检查文件版本、数字签名和哈希；默认启动显示用法。", ["Sysinternals", "签名", "哈希"], "样本初筛"),
    tool("Strings", "文件与样本分析", "命令行", "response_pack/SysinternalsSuite/strings64.exe", "从二进制文件提取可打印字符串；默认启动显示用法。", ["Sysinternals", "字符串"], "样本初筛"),
    tool("PEview", "文件与样本分析", "GUI应用", "response_pack/ProcessHacker/x64/peview.exe", "查看 PE 文件结构、节区和导入导出信息。", ["PE", "静态分析"], "样本初筛"),
    tool("Hash 计算器", "文件与样本分析", "GUI应用", "blue_legacy/Tools/BT-Tools/hash/Hash.exe", "计算文件哈希，用于样本标识与完整性核对。", ["哈希", "完整性"], "取证辅助"),
    tool("WinHex", "文件与样本分析", "GUI应用", "blue_legacy/Tools/BT-Tools/winhex/WinHex.exe", "十六进制查看与磁盘/文件取证辅助工具。", ["十六进制", "磁盘取证"], "取证辅助"),
    tool("Everything", "文件与样本分析", "GUI应用", "blue_legacy/Tools/BT-Tools/Everything/Everything.exe", "快速检索本机文件名，适合定位落地文件和可疑路径。", ["文件检索", "时间线"], "取证辅助"),
    {**tool("Streams", "文件与样本分析", "命令行", "response_pack/SysinternalsSuite/streams64.exe", "检查文件和目录中的 NTFS 备用数据流；不预置删除参数。", ["Sysinternals", "ADS", "NTFS"], "Sysinternals"), "params": "-?"},
    {**tool("NTFSInfo", "文件与样本分析", "命令行", "response_pack/SysinternalsSuite/ntfsinfo64.exe", "查看 NTFS 卷及主文件表等文件系统元数据。", ["Sysinternals", "NTFS", "元数据"], "Sysinternals"), "params": "-?"},
    tool("AccessEnum", "文件与样本分析", "GUI应用", "response_pack/SysinternalsSuite/AccessEnum.exe", "查看目录、文件和注册表树的权限差异，辅助定位异常授权。", ["Sysinternals", "权限", "ACL"], "Sysinternals"),
    {**tool("YARA-X", "文件与样本分析", "命令行", "forensics/yara-x/yr.exe", "使用 YARA 规则对文件和目录进行模式匹配与恶意样本分类。", ["YARA", "规则匹配", "样本"], "样本分析"), "params": "--help", "version": "1.15.0", "origin": "VirusTotal 官方 GitHub Release"},
    {**tool("capa", "文件与样本分析", "命令行", "forensics/capa/capa.exe", "识别 PE、ELF、.NET、Shellcode 等文件中可能具备的行为能力。", ["能力识别", "ATT&CK", "静态分析"], "样本分析"), "params": "-h", "version": "9.4.0", "origin": "Mandiant FLARE 官方 GitHub Release"},
    {**tool("FLOSS", "文件与样本分析", "命令行", "forensics/floss/floss.exe", "从恶意程序中提取静态、栈、紧凑和解码后的混淆字符串。", ["字符串", "解混淆", "静态分析"], "样本分析"), "params": "-h", "version": "3.1.1", "origin": "Mandiant FLARE 官方 GitHub Release"},

    tool("D盾 WebShell 查杀", "Web与内存马排查", "GUI应用", "response_pack/d_safe_2.1.8.9/D_Safe_Manage.exe", "Web 目录安全检查与 WebShell 排查工具。", ["WebShell", "网站"], "Web 应急"),
    tool("河马 WebShell 查杀", "Web与内存马排查", "GUI应用", "blue_legacy/Tools/BT-Response/HeMawebShell/qhm.exe", "WebShell 检测与网站文件排查工具。", ["WebShell", "查杀"], "Web 应急"),
    tool("WScan Web 查杀", "Web与内存马排查", "GUI应用", "blue_legacy/Tools/BT-Response/wscan/wscan.exe", "Web 目录恶意文件扫描工具。", ["WebShell", "扫描"], "Web 应急"),
    tool("Java 内存马排查资料", "Web与内存马排查", "批处理", "launchers/open_java_memshell_folder.cmd", "打开 Java 内存马扫描资料目录；不会自动执行其中脚本。", ["Java", "内存马", "目录"], "内存马排查"),
    tool("Shell Analyzer 资料", "Web与内存马排查", "批处理", "launchers/open_shell_analyzer_folder.cmd", "打开 Shell Analyzer JAR 目录；不会自动加载 Agent 或运行 JAR。", ["Java", "内存马", "目录"], "内存马排查"),

    tool("LinuxCheck", "Linux应急响应", "批处理", "launchers/open_linuxcheck_folder.cmd", "打开 LinuxCheck 脚本目录；请复制到授权主机后审阅并明确执行。", ["Linux", "脚本", "目录"], "Linux 排查"),
    tool("WhoHK Linux 应急包", "Linux应急响应", "批处理", "launchers/open_whohk_folder.cmd", "打开 WhoHK Linux 应急响应脚本和离线包目录，不自动执行。", ["Linux", "脚本", "目录"], "Linux 排查"),

    tool("勒索与挖矿专杀", "恢复与加固", "批处理", "blue_legacy/Tools/BT-Response/wannamineWanncryPowershell/start.bat", "用于 WannaMine/WannaCry 等威胁处置；可能终止进程或修改系统，仅在确认感染和授权后运行。", ["专杀", "高影响", "管理员"], "威胁清除"),
]


def command(label, value, note=""):
    return {"label": label, "command": value, "note": note}


COMMAND_GUIDES = {
    "PsInfo": [
        command("查看本机概要", "PsInfo64.exe"),
        command("列出已安装热修复", "PsInfo64.exe -h"),
        command("列出已安装应用", "PsInfo64.exe -s"),
        command("查看磁盘卷信息", "PsInfo64.exe -d"),
        command("导出本机 CSV", "PsInfo64.exe -c > psinfo-local.csv", "重定向语法请在 CMD 中使用。"),
        command("查询远程主机", r"PsInfo64.exe \\HOSTNAME", "远程主机需启用 Remote Registry，当前账户需有读取权限。"),
        command("批量查询主机清单", "PsInfo64.exe @hosts.txt -c > psinfo-fleet.csv", "hosts.txt 每行一个主机名；如需凭据请省略 -p，让程序隐藏提示输入密码。"),
    ],
    "Coreinfo": [
        command("查看本机 CPU 拓扑", "Coreinfo64.exe"),
        command("查看完整帮助", "Coreinfo64.exe -?"),
    ],
    "Handle": [
        command("枚举本机打开句柄", "handle64.exe"),
        command("查看完整帮助", "handle64.exe -?"),
    ],
    "ListDLLs": [
        command("枚举进程加载的 DLL", "Listdlls64.exe"),
        command("查看完整帮助", "Listdlls64.exe -?"),
    ],
    "Sysmon": [
        command("查看帮助", "Sysmon64.exe -?", "仅展示帮助；安装服务前请先审阅配置与官方文档。"),
    ],
    "Sigcheck": [
        command("查看完整帮助", "sigcheck64.exe -?"),
        command("计算样本哈希", "sigcheck64.exe -h sample.exe"),
    ],
    "Strings": [
        command("提取样本字符串", "strings64.exe sample.exe"),
        command("最短长度设为 8", "strings64.exe -n 8 sample.exe"),
        command("查看完整帮助", "strings64.exe -?"),
    ],
    "LogonSessions": [
        command("枚举本机登录会话", "logonsessions64.exe"),
        command("同时显示会话内进程", "logonsessions64.exe -p"),
        command("查看完整帮助", "logonsessions64.exe -?"),
    ],
    "PsLoggedOn": [
        command("查看本机登录用户", "PsLoggedon64.exe -l"),
        command("查看本机全部会话", "PsLoggedon64.exe"),
        command("查看完整帮助", "PsLoggedon64.exe -?"),
    ],
    "Autorunsc": [
        command("导出全部启动位置为 CSV", "autorunsc64.exe -a * -c > autoruns.csv", "重定向语法请在 CMD 中使用；首次使用可能显示许可确认。"),
        command("只显示未签名项目", "autorunsc64.exe -u"),
        command("查看完整帮助", "autorunsc64.exe -?"),
    ],
    "PipeList": [
        command("列出本机命名管道", "pipelist64.exe"),
        command("查看完整帮助", "pipelist64.exe -?"),
    ],
    "Tcpvcon": [
        command("显示全部 TCP/UDP 端点", "tcpvcon64.exe -a"),
        command("导出 CSV", "tcpvcon64.exe -a -c > tcp-endpoints.csv", "重定向语法请在 CMD 中使用。"),
        command("查看完整帮助", "tcpvcon64.exe -?"),
    ],
    "Streams": [
        command("递归检查指定目录 ADS", r"streams64.exe -s C:\Evidence", "只读枚举；未提供 -d 删除参数。"),
        command("查看完整帮助", "streams64.exe -?"),
    ],
    "NTFSInfo": [
        command("查看 C 盘 NTFS 元数据", "ntfsinfo64.exe C:"),
        command("查看完整帮助", "ntfsinfo64.exe -?"),
    ],
    "Hayabusa": [
        command("查看完整帮助", "hayabusa-3.9.0-win-x64.exe -h"),
        command("分析 EVTX 目录并输出 CSV 时间线", r'hayabusa-3.9.0-win-x64.exe csv-timeline -d "C:\Evidence\EVTX" -o timeline.csv', "会读取指定 EVTX 并在当前目录写入 timeline.csv。"),
    ],
    "Volatility 3": [
        command("识别 Windows 内存镜像", "vol.exe -f memory.raw windows.info"),
        command("列出进程", "vol.exe -f memory.raw windows.pslist"),
        command("扫描网络对象", "vol.exe -f memory.raw windows.netscan"),
        command("检查可疑内存区域", "vol.exe -f memory.raw windows.malfind"),
        command("查看完整帮助", "vol.exe -h"),
    ],
    "YARA-X": [
        command("查看完整帮助", "yr.exe --help"),
        command("用规则扫描单个样本", "yr.exe scan rules.yar sample.exe", "只读取规则与目标文件，不会执行样本。"),
    ],
    "capa": [
        command("分析样本能力", "capa.exe sample.exe", "静态解析样本，不会执行样本。"),
        command("输出 JSON", "capa.exe -j sample.exe > capa-result.json", "重定向语法请在 CMD 中使用。"),
        command("查看完整帮助", "capa.exe -h"),
    ],
    "FLOSS": [
        command("提取样本字符串", "floss.exe sample.exe", "静态解析样本，不会执行样本。"),
        command("只提取栈与紧凑字符串", "floss.exe --only stack tight -- sample.exe"),
        command("查看完整帮助", "floss.exe -h"),
    ],
    "MFTECmd": [
        command("解析 $MFT 并导出 CSV", r'MFTECmd.exe -f "C:\Evidence\$MFT" --csv "C:\Evidence\Output"'),
        command("查看完整帮助", "MFTECmd.exe -h"),
    ],
    "EvtxECmd": [
        command("批量解析 EVTX 并导出 CSV", r'EvtxECmd.exe -d "C:\Evidence\EVTX" --csv "C:\Evidence\Output"'),
        command("查看完整帮助", "EvtxECmd.exe -h"),
    ],
    "PECmd": [
        command("批量解析 Prefetch", r'PECmd.exe -d "C:\Evidence\Prefetch" --csv "C:\Evidence\Output"'),
        command("查看完整帮助", "PECmd.exe -h"),
    ],
    "AmcacheParser": [
        command("解析 Amcache hive", r'AmcacheParser.exe -f "C:\Evidence\Amcache.hve" --csv "C:\Evidence\Output"'),
        command("查看完整帮助", "AmcacheParser.exe -h"),
    ],
    "AppCompatCacheParser": [
        command("解析 SYSTEM hive 中的 Shimcache", r'AppCompatCacheParser.exe -f "C:\Evidence\SYSTEM" --csv "C:\Evidence\Output"'),
        command("查看完整帮助", "AppCompatCacheParser.exe -h"),
    ],
    "RECmd": [
        command("解析单个注册表 hive", r'RECmd.exe -f "C:\Evidence\NTUSER.DAT" --csv "C:\Evidence\Output"'),
        command("查看完整帮助", "RECmd.exe -h"),
    ],
}


OFFICIAL_URLS = {
    "PsInfo": "https://learn.microsoft.com/sysinternals/downloads/psinfo",
    "Coreinfo": "https://learn.microsoft.com/sysinternals/downloads/coreinfo",
    "Autoruns": "https://learn.microsoft.com/sysinternals/downloads/autoruns",
    "Process Explorer": "https://learn.microsoft.com/sysinternals/downloads/process-explorer",
    "Process Monitor": "https://learn.microsoft.com/sysinternals/downloads/procmon",
    "Handle": "https://learn.microsoft.com/sysinternals/downloads/handle",
    "ListDLLs": "https://learn.microsoft.com/sysinternals/downloads/listdlls",
    "TCPView": "https://learn.microsoft.com/sysinternals/downloads/tcpview",
    "Sysmon": "https://learn.microsoft.com/sysinternals/downloads/sysmon",
    "RAMMap": "https://learn.microsoft.com/sysinternals/downloads/rammap",
    "VMMap": "https://learn.microsoft.com/sysinternals/downloads/vmmap",
    "Sigcheck": "https://learn.microsoft.com/sysinternals/downloads/sigcheck",
    "Strings": "https://learn.microsoft.com/sysinternals/downloads/strings",
    "LogonSessions": "https://learn.microsoft.com/sysinternals/downloads/logonsessions",
    "PsLoggedOn": "https://learn.microsoft.com/sysinternals/downloads/psloggedon",
    "Autorunsc": "https://learn.microsoft.com/sysinternals/downloads/autoruns",
    "PipeList": "https://learn.microsoft.com/sysinternals/downloads/pipelist",
    "Tcpvcon": "https://learn.microsoft.com/sysinternals/downloads/tcpview",
    "Streams": "https://learn.microsoft.com/sysinternals/downloads/streams",
    "NTFSInfo": "https://learn.microsoft.com/sysinternals/downloads/ntfsinfo",
    "AccessEnum": "https://learn.microsoft.com/sysinternals/downloads/accessenum",
    "Hayabusa": "https://github.com/Yamato-Security/hayabusa",
    "Volatility 3": "https://github.com/volatilityfoundation/volatility3",
    "YARA-X": "https://virustotal.github.io/yara-x/",
    "capa": "https://github.com/mandiant/capa",
    "FLOSS": "https://github.com/mandiant/flare-floss",
    "MFTECmd": "https://github.com/EricZimmerman/MFTECmd",
    "EvtxECmd": "https://github.com/EricZimmerman/evtx",
    "PECmd": "https://github.com/EricZimmerman/PECmd",
    "AmcacheParser": "https://github.com/EricZimmerman/AmcacheParser",
    "AppCompatCacheParser": "https://github.com/EricZimmerman/AppCompatCacheParser",
    "RECmd": "https://github.com/EricZimmerman/RECmd",
}


USAGE_NOTES = {
    "PsInfo": "无参数时读取本机信息。远程查询依赖目标机 Remote Registry 服务和相应 HKLM\\System 读取权限；不要把明文密码写进命令模板。",
    "NoPTrace Collector": "采集前先确认输出目录剩余空间；采集结果可能包含主机敏感信息，应按事件证据管理。",
    "DumpIt x64": "启动采集前确认管理员权限、输出介质空间和证据编号；完成后立即计算镜像哈希。",
    "Sysmon": "当前默认参数为 -?，不会自动安装服务。安装或更新配置属于系统变更，需走处置审批。",
    "勒索与挖矿专杀": "此工具可能终止进程或修改系统。建议先完成内存、进程、网络和日志证据保全。",
    "Autorunsc": "建议先导出结果再分析。不要在未完成证据保全时使用可能修改启动项的其他工具。",
    "PsLoggedOn": "默认只调查本机；对远程主机查询会产生网络和远程注册表访问痕迹。",
    "Streams": "只使用枚举功能；`-d` 会删除备用数据流，因此不加入任何命令模板。",
    "AccessEnum": "用于权限审阅；本卡片不预置任何权限修改操作。",
    "Hayabusa": "规则文件含恶意行为关键词，可能触发安全软件告警；不要为方便而关闭防护。分析会写出时间线文件，建议输出到独立案件目录。",
    "Volatility 3": "只对内存镜像副本分析。缺少符号时可能联网下载并在工具目录缓存；隔离环境应提前准备符号包。",
    "YARA-X": "扫描前先审阅规则来源与范围；避免直接递归扫描整块系统盘，以免产生大量读取和误报。",
    "capa": "静态分析结果是能力线索，不等同于确认恶意；对加壳样本可能不完整。",
    "FLOSS": "只对样本副本进行静态解析；输出可能包含域名、路径、密钥等敏感信息，应纳入案件数据管理。",
    "MFTECmd": "优先解析证据副本并输出到独立目录；不要直接修改原始 $MFT。",
    "EvtxECmd": "建议分析导出的 EVTX 副本；结果目录可能包含主机名、用户和命令行等敏感信息。",
    "PECmd": "Prefetch 只能证明程序相关痕迹，不能单独等同于用户实际执行结论。",
    "AmcacheParser": "Amcache 是关联线索，不应仅凭单一条目下恶意结论。",
    "AppCompatCacheParser": "Shimcache 的记录语义随系统版本变化，应结合 Prefetch、Amcache、事件日志和文件时间线判断。",
    "RECmd": "仅解析 hive 副本；批处理定义会影响提取范围，使用前应审阅 BatchExamples。",
}


def enrich_tool_manuals(records):
    for record in records:
        path =str (record .get ("path","")or"")
        group =str (record .get ("group","")or"")
        name =str (record .get ("name","")or"")
        explicit_origin =str (record .get ("origin","")or"").strip ()
        if explicit_origin :
            origin =explicit_origin
        elif group =="Sysinternals":
            origin ="Microsoft Sysinternals Suite（桌面应急响应包）"
        elif group =="Comae":
            origin ="Comae Toolkit（桌面应急响应包）"
        elif name in {"FullEventLogView","BrowsingHistoryView","LastActivityView"}:
            origin ="NirSoft 工具集（离线收录）"
        elif path .startswith ("blue_legacy/"):
            origin ="原蓝队应急响应工具箱（离线收录）"
        else :
            origin ="桌面应急响应攻击包（离线收录）"
        record ["origin"]=origin
        if name in OFFICIAL_URLS :
            record ["official_url"]=OFFICIAL_URLS [name ]
        if name in USAGE_NOTES :
            record ["usage_notes"]=USAGE_NOTES [name ]
        if name in COMMAND_GUIDES :
            record ["command_examples"]=COMMAND_GUIDES [name ]


enrich_tool_manuals (TOOLS )


def build(root: Path) -> None:
    root = root.resolve()
    missing = [item["path"] for item in TOOLS if not (root / "tools" / item["path"]).is_file()]
    if missing:
        raise FileNotFoundError("工具入口缺失：\n" + "\n".join(missing))
    weighted = []
    for index, item in enumerate(TOOLS):
        record = dict(item)
        record["weight"] = index
        record["path"] = str(root / "tools" / record["path"])
        weighted.append(record)
    snapshot = CatalogRepository(root, CATEGORIES).save(weighted, CATEGORIES)
    print(f"IRTools catalog: {len(snapshot.tools)} tools, revision {snapshot.revision}")


if __name__ == "__main__":
    build(PROJECT_ROOT)
