#!/usr/bin/env python3
"""
影院座位锁定系统 - 测试运行脚本
运行所有单元测试并生成测试报告
"""

from trace import CoverageResults
import unittest
import sys
import os
import time
from datetime import datetime

def run_tests():
    """运行所有测试并生成报告"""
    
    # 添加项目路径，确保可以导入 cinema 模块
    sys.path.insert(0, os.path.dirname(__file__))
    
    print("=" * 60)
    print("影院座位锁定系统 - 单元测试")
    print("=" * 60)
    print(f"开始时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()
    
    # 发现并运行所有测试
    loader = unittest.TestLoader()
    start_dir = 'tests'
    
    # 检查测试目录是否存在
    if not os.path.exists(start_dir):
        print(f"错误: 测试目录 '{start_dir}' 不存在")
        return 1
    
    print("发现测试用例...")
    suite = loader.discover(start_dir, pattern='test_*.py')
    
    # 统计测试用例数量
    test_count = suite.countTestCases()
    print(f"找到 {test_count} 个测试用例")
    print()
    
    # 运行测试
    runner = unittest.TextTestRunner(verbosity=2)
    start_time = time.time()
    result = runner.run(suite)
    end_time = time.time()
    
    # 计算执行时间
    execution_time = end_time - start_time
    
    # 输出测试统计
    print()
    print("=" * 60)
    print("测试结果统计")
    print("=" * 60)
    print(f"运行测试: {result.testsRun}")
    print(f"失败: {len(result.failures)}")
    print(f"错误: {len(result.errors)}")
    print(f"跳过: {len(result.skipped)}")
    print(f"执行时间: {execution_time:.2f} 秒")
    print(f"结束时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    # 测试通过率计算
    total_issues = len(result.failures) + len(result.errors)
    if result.testsRun > 0:
        success_rate = (result.testsRun - total_issues) / result.testsRun * 100
        print(f"通过率: {success_rate:.1f}%")
    else:
        print("通过率: 0.0% (没有运行任何测试)")
    
    print("=" * 60)
    
    # 如果有失败或错误，详细输出
    if result.failures:
        print("\n失败的测试:")
        print("-" * 40)
        for test, traceback in result.failures:
            print(f"❌ {test}")
            print(f"   错误: {traceback.splitlines()[-1]}")
    
    if result.errors:
        print("\n错误的测试:")
        print("-" * 40)
        for test, traceback in result.errors:
            print(f"💥 {test}")
            print(f"   错误: {traceback.splitlines()[-1]}")
    
    if result.skipped:
        print("\n跳过的测试:")
        print("-" * 40)
        for test, reason in result.skipped:
            print(f"⏭️  {test}")
            print(f"   原因: {reason}")
    
    # 返回退出码
    return 0 if result.wasSuccessful() else 1

def run_with_coverage():
    print("使用覆盖率工具运行测试...")
    cov = CoverageResults.Coverage()
    cov.start()
    
    exit_code = run_tests()
    
    cov.stop()
    cov.save()
    
    print("\n" + "=" * 60)
    print("测试覆盖率报告")
    print("=" * 60)
    cov.report()
    
    # 生成HTML报告
    html_report_dir = 'htmlcov'
    cov.html_report(directory=html_report_dir)
    print(f"\nHTML覆盖率报告已生成到: {html_report_dir}/index.html")
    
    return exit_code

if __name__ == '__main__':
    # 检查是否使用覆盖率模式
    if '--coverage' in sys.argv or '-c' in sys.argv:
        sys.exit(run_with_coverage())
    else:
        sys.exit(run_tests())