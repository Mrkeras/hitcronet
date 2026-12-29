# hitcronet 0.1.4 发布验证 / Release validation

2026-12-29 · 源码提交 [`1957a89`](https://github.com/mr-keras/hitcronet/commit/1957a8993f8f9fab756b744e1dbd4f572c33abe3) · [PyPI](https://pypi.org/project/hitcronet/0.1.4/#files) · [GitHub Release](https://github.com/mr-keras/hitcronet/releases/tag/v0.1.4)

发布文件包括 Linux x64、macOS 12+ arm64 和 Windows x64 wheel，以及源码包。三个 wheel 和源码包均通过 `twine check --strict`；各文件的 SHA-256 见 Release 附件 `SHA256SUMS.txt`。

## Linux x64 安装验证

- 文件：`hitcronet-0.1.4-py3-none-manylinux_2_34_x86_64.whl`
- SHA-256：`5a0dd517453271618b4d7b498f3642d59ed03d828471fdeebfaa1101d9fa665e`
- `auditwheel show`（6.8.2） 确认 `manylinux_2_34_x86_64`。在 PyPA 的 AlmaLinux 9.9 容器（glibc 2.34、Python 3.12.16）中断网安装，`pip check` 通过，`ldd` 无缺失依赖，GLib 和 NSS 从 wheel 加载。
- 不挂载源码包的 `src` 目录，使用已安装的 wheel 与内置动态库运行 `python -m pytest -q tests --ignore=tests/test_11.py`：**261 passed，0 failed，0 errors，0 skipped**。排除项是访问公网的独立脚本。
- 在没有预装 GLib 和 NSS 的 Debian 12 容器（glibc 2.36）中，客户端正常启停。默认校验拒绝本地自签证书（`-202`）；仅对本地对照请求设置 `verify=False` 后返回 HTTP 200。glibc 2.34 容器中的结果相同。
- 两个环境均为 Apple Silicon 宿主模拟 `linux/amd64`，不代表原生 x64 硬件、Linux arm64、musl 或 glibc 2.34 以下版本的验证结果。

Release 附件 `hitcronet-0.1.4-verification.zip` 包含镜像摘要、检查脚本、`auditwheel` 与 `ldd` 输出、JUnit 报告及 Debian 验证日志。

All 261 local tests passed against the installed Linux x64 wheel on glibc 2.34. The Debian 12 smoke test also passed without system GLib or NSS. Both runs used emulated x86-64 containers.

---

# 历史记录：v0.1.0 发布验证 / Historical results

Chromium 145.0.7632.218，2026-12-10。所有测试使用本仓库 Python 源码及真实平台动态库；公网脚本单独执行，不计入 pytest 数量。

| 平台 / Platform | 完整 pytest / Full suite | 环境 / Environment |
| --- | --- | --- |
| macOS arm64 | 199 passed，0 failures/errors/skips，41.00 秒 | Apple Silicon，本机 Python 3.13 |
| Linux x64 | 199 passed，0 failures/errors/skips，48.24 秒 | Ubuntu 22.04.5，Docker Desktop / Rosetta x64 模拟 |
| Windows x64 | 197 passed，2 POSIX-only skipped，0 failures/errors，83.10 秒；原生门禁 82 passed，0 skipped | Windows x64，Python 3.13.13，VS 2022 Build Tools，SDK 10.0.26100 Debugging Tools |

## Windows 构建 / Windows build

Chromium 默认 Rust 1.93-dev 在 root_store_tool 链接时缺少 f16 辅助符号；系统 stable 不支持 Chromium 必需的 `-Z` 参数。本版使用官方 nightly `rustc 1.102.0-nightly (4d56d8a17 2026-12-09)`，通过 `--rust-sysroot` 显式选择，禁用 Rust ThinLTO 并记录编译器版本。未修改系统默认 stable 工具链。

Windows net 测试模板选择、unchecked calloc 分发表、关闭 PartitionAlloc 时的 OOM 常量，以及 aligned allocator API 条件修正，均已纳入完整补丁及 SHA-256 manifest（53 个文件），统一 build --test 入口已验证。C ABI stub 使用 MinGW-w64 GCC，之前排除的 HTTP/2 ABI 用例现已运行。

The Windows build uses an explicit official nightly Rust sysroot. The four
Chromium compatibility fixes are included in the tracked patch and checksum
manifest. The unified build command validates all 82 native checks with zero
skips; full-suite results include the platform-specific snapshot exclusions.

## 发行包 / Artifacts

Windows x64、macOS arm64 wheel 在各自平台构建，带一个对应平台 Cronet 动态库。安装验证必须清除外部库路径，确认自动发现、ABI 版本和引擎创建/关闭。GitHub Release 附源码包、Linux x64 原生库和 SHA-256 校验文件。

Linux 未验证 manylinux 基线，本版不发布 manylinux wheel。Windows ARM64、macOS x64、Linux ARM64 未验证。GitHub 发布与 PyPI 上传是独立动作，本次只发布 GitHub Release。

Linux testing uses emulation, not native x64 hardware. Manylinux compatibility
and the remaining architectures are unverified. This publication is a GitHub
Release; it does not upload files to PyPI.

## 报告 / Reports

- [macOS JUnit](../native/macos/verification/release-full-20261210.xml)
- [Linux JUnit](../native/linux/verification/release-full-20261210.xml)
- [Windows native JUnit](../native/windows/verification/native-tests.xml)
- [Windows full-suite JUnit](../native/windows/verification/full-regression.xml)
- [Windows build summary](../native/windows/verification/build-summary.json)
