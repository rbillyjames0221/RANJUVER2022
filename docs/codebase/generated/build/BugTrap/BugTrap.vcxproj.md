# RanSource/BugTrap/BugTrap.vcxproj

Source: [RanSource/BugTrap/BugTrap.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.vcxproj)


## Build settings by configuration


### PropertyGroup `(all)`
- `WindowsTargetPlatformVersion`: `10.0`

### PropertyGroup `"<string>"=="<string>"`
- `ConfigurationType`: `DynamicLibrary`
- `PlatformToolset`: `v143`
- `CharacterSet`: `MultiByte`

### PropertyGroup `"<string>"=="<string>"`
- `ConfigurationType`: `DynamicLibrary`
- `PlatformToolset`: `v143`
- `WholeProgramOptimization`: `false`
- `CharacterSet`: `MultiByte`

### PropertyGroup `"<string>"=="<string>"`
- `OutDir`: `..\_Bin\Data`
- `IntDir`: `$(SolutionDir)_Build\$(Configuration)\$(ProjectName)\`
- `TargetName`: `BugTrapD`

### PropertyGroup `"<string>"=="<string>"`
- `OutDir`: `..\_Bin\Data`
- `IntDir`: `$(SolutionDir)_Build\$(Configuration)\$(ProjectName)\`
- `TargetName`: `BugTrap`

### ItemDefinitionGroup `"<string>"=="<string>"`
- `PrecompiledHeader`: `Use`
- `Optimization`: `Disabled`
- `PreprocessorDefinitions`: `WIN32;_DEBUG;_WINDOWS;_USRDLL;BUGTRAP_EXPORTS;%(PreprocessorDefinitions);_WINSOCK_DEPRECATED_NO_WARNINGS`
- `PrecompiledHeaderFile`: `stdafx.h`
- `AdditionalIncludeDirectories`: `$(ProjectDir);$(ProjectDir)res;$(ProjectDir)Sources;$(SolutionDir)Lib_ZLib/Sources`
- `RuntimeLibrary`: `MultiThreadedDebug`
- `SubSystem`: `Windows`
- `AdditionalDependencies`: `ws2_32.lib;comctl32.lib;shlwapi.lib;version.lib;wininet.lib;nothrownew.obj;%(AdditionalDependencies)`

### ItemDefinitionGroup `"<string>"=="<string>"`
- `PrecompiledHeader`: `Use`
- `Optimization`: `MaxSpeed`
- `PreprocessorDefinitions`: `WIN32;NDEBUG;_WINDOWS;_USRDLL;BUGTRAP_EXPORTS;%(PreprocessorDefinitions);_WINSOCK_DEPRECATED_NO_WARNINGS`
- `PrecompiledHeaderFile`: `stdafx.h`
- `AdditionalIncludeDirectories`: `$(ProjectDir);$(ProjectDir)res;$(SolutionDir)Lib_ZLib`
- `RuntimeLibrary`: `MultiThreaded`
- `SubSystem`: `Windows`
- `AdditionalDependencies`: `ws2_32.lib;comctl32.lib;shlwapi.lib;version.lib;wininet.lib;nothrownew.obj;%(AdditionalDependencies)`

### ItemGroup `(all)`
- `PrecompiledHeader`: `Create`
- `PrecompiledHeader`: `Create`


## Project membership and references


- `ProjectConfiguration` `Debug\|Win32`

- `ProjectConfiguration` `Release\|Win32`

- `ClInclude` `stdafx.h` → [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h)

- `ClInclude` `resource.h` → [RanSource/BugTrap/resource.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/resource.h)

- `ClInclude` `AboutDlg.h` → [RanSource/BugTrap/AboutDlg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AboutDlg.h)

- `ClInclude` `AnimProgressBar.h` → [RanSource/BugTrap/AnimProgressBar.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.h)

- `ClInclude` `Array.h` → [RanSource/BugTrap/Array.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Array.h)

- `ClInclude` `BaseStream.h` → [RanSource/BugTrap/BaseStream.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BaseStream.h)

- `ClInclude` `BTAtlWindow.h` → [RanSource/BugTrap/BTAtlWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h)

- `ClInclude` `BTMfcWindow.h` → [RanSource/BugTrap/BTMfcWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h)

- `ClInclude` `BTTrace.h` → [RanSource/BugTrap/BTTrace.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTTrace.h)

- `ClInclude` `Buffer.h` → [RanSource/BugTrap/Buffer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Buffer.h)

- `ClInclude` `BugTrap.h` → [RanSource/BugTrap/BugTrap.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.h)

- `ClInclude` `BugTrapNet.h` → [RanSource/BugTrap/BugTrapNet.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapNet.h)

- `ClInclude` `BugTrapUI.h` → [RanSource/BugTrap/BugTrapUI.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.h)

- `ClInclude` `BugTrapUtils.h` → [RanSource/BugTrap/BugTrapUtils.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h)

- `ClInclude` `CMapi.h` → [RanSource/BugTrap/CMapi.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.h)

- `ClInclude` `ColHelper.h` → [RanSource/BugTrap/ColHelper.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.h)

- `ClInclude` `DescribeErrorDlg.h` → [RanSource/BugTrap/DescribeErrorDlg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.h)

- `ClInclude` `Encoding.h` → [RanSource/BugTrap/Encoding.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.h)

- `ClInclude` `EnumProcess.h` → [RanSource/BugTrap/EnumProcess.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.h)

- `ClInclude` `FileStream.h` → [RanSource/BugTrap/FileStream.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.h)

- `ClInclude` `Globals.h` → [RanSource/BugTrap/Globals.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Globals.h)

- `ClInclude` `Hash.h` → [RanSource/BugTrap/Hash.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Hash.h)

- `ClInclude` `HexView.h` → [RanSource/BugTrap/HexView.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.h)

- `ClInclude` `HyperLink.h` → [RanSource/BugTrap/HyperLink.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.h)

- `ClInclude` `ImageView.h` → [RanSource/BugTrap/ImageView.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ImageView.h)

- `ClInclude` `InMemLogFile.h` → [RanSource/BugTrap/InMemLogFile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.h)

- `ClInclude` `InputStream.h` → [RanSource/BugTrap/InputStream.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InputStream.h)

- `ClInclude` `InterfacePtr.h` → [RanSource/BugTrap/InterfacePtr.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InterfacePtr.h)

- `ClInclude` `LayoutManager.h` → [RanSource/BugTrap/LayoutManager.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.h)

- `ClInclude` `LeakWatcher.h` → [RanSource/BugTrap/LeakWatcher.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LeakWatcher.h)

- `ClInclude` `List.h` → [RanSource/BugTrap/List.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/List.h)

- `ClInclude` `LogFile.h` → [RanSource/BugTrap/LogFile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.h)

- `ClInclude` `LogLink.h` → [RanSource/BugTrap/LogLink.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogLink.h)

- `ClInclude` `LogStream.h` → [RanSource/BugTrap/LogStream.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogStream.h)

- `ClInclude` `MachineInfoDlg.h` → [RanSource/BugTrap/MachineInfoDlg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MachineInfoDlg.h)

- `ClInclude` `MachineStateDlg.h` → [RanSource/BugTrap/MachineStateDlg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MachineStateDlg.h)

- `ClInclude` `MainDlg.h` → [RanSource/BugTrap/MainDlg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MainDlg.h)

- `ClInclude` `MemStream.h` → [RanSource/BugTrap/MemStream.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.h)

- `ClInclude` `ModuleImportTable.h` → [RanSource/BugTrap/ModuleImportTable.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ModuleImportTable.h)

- `ClInclude` `NetThunks.h` → [RanSource/BugTrap/NetThunks.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.h)

- `ClInclude` `OutputStream.h` → [RanSource/BugTrap/OutputStream.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/OutputStream.h)

- `ClInclude` `PreviewDlg.h` → [RanSource/BugTrap/PreviewDlg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.h)

- `ClInclude` `ResManager.h` → [RanSource/BugTrap/ResManager.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ResManager.h)

- `ClInclude` `SendMailDlg.h` → [RanSource/BugTrap/SendMailDlg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SendMailDlg.h)

- `ClInclude` `SimpleDlg.h` → [RanSource/BugTrap/SimpleDlg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.h)

- `ClInclude` `SmartPtr.h` → [RanSource/BugTrap/SmartPtr.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SmartPtr.h)

- `ClInclude` `Splitter.h` → [RanSource/BugTrap/Splitter.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.h)

- `ClInclude` `Stream.h` → [RanSource/BugTrap/Stream.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Stream.h)

- `ClInclude` `StrHolder.h` → [RanSource/BugTrap/StrHolder.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.h)

- `ClInclude` `StrStream.h` → [RanSource/BugTrap/StrStream.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrStream.h)

- `ClInclude` `SymEngine.h` → [RanSource/BugTrap/SymEngine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.h)

- `ClInclude` `SymEngineNet.h` → [RanSource/BugTrap/SymEngineNet.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.h)

- `ClInclude` `TextFormat.h` → [RanSource/BugTrap/TextFormat.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.h)

- `ClInclude` `TextLogFile.h` → [RanSource/BugTrap/TextLogFile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.h)

- `ClInclude` `TextView.h` → [RanSource/BugTrap/TextView.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.h)

- `ClInclude` `ThemeXP.h` → [RanSource/BugTrap/ThemeXP.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.h)

- `ClInclude` `TransferProgressDlg.h` → [RanSource/BugTrap/TransferProgressDlg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.h)

- `ClInclude` `VersionInfo.h` → [RanSource/BugTrap/VersionInfo.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/VersionInfo.h)

- `ClInclude` `VersionInfoString.h` → [RanSource/BugTrap/VersionInfoString.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/VersionInfoString.h)

- `ClInclude` `WaitCursor.h` → [RanSource/BugTrap/WaitCursor.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitCursor.h)

- `ClInclude` `WaitDlg.h` → [RanSource/BugTrap/WaitDlg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.h)

- `ClInclude` `XmlLogFile.h` → [RanSource/BugTrap/XmlLogFile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.h)

- `ClInclude` `XmlReader.h` → [RanSource/BugTrap/XmlReader.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.h)

- `ClInclude` `XmlWriter.h` → [RanSource/BugTrap/XmlWriter.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.h)

- `ClCompile` `stdafx.cpp` → [RanSource/BugTrap/stdafx.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.cpp)

- `ClCompile` `AboutDlg.cpp` → [RanSource/BugTrap/AboutDlg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AboutDlg.cpp)

- `ClCompile` `AnimProgressBar.cpp` → [RanSource/BugTrap/AnimProgressBar.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AnimProgressBar.cpp)

- `ClCompile` `AssemblyInfo.cpp` → [RanSource/BugTrap/AssemblyInfo.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/AssemblyInfo.cpp)

- `ClCompile` `BugTrap.cpp` → [RanSource/BugTrap/BugTrap.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.cpp)

- `ClCompile` `BugTrapNet.cpp` → [RanSource/BugTrap/BugTrapNet.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapNet.cpp)

- `ClCompile` `BugTrapUI.cpp` → [RanSource/BugTrap/BugTrapUI.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUI.cpp)

- `ClCompile` `BugTrapUtils.cpp` → [RanSource/BugTrap/BugTrapUtils.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.cpp)

- `ClCompile` `CMapi.cpp` → [RanSource/BugTrap/CMapi.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/CMapi.cpp)

- `ClCompile` `ColHelper.cpp` → [RanSource/BugTrap/ColHelper.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ColHelper.cpp)

- `ClCompile` `DescribeErrorDlg.cpp` → [RanSource/BugTrap/DescribeErrorDlg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/DescribeErrorDlg.cpp)

- `ClCompile` `Encoding.cpp` → [RanSource/BugTrap/Encoding.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp)

- `ClCompile` `EnumProcess.cpp` → [RanSource/BugTrap/EnumProcess.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/EnumProcess.cpp)

- `ClCompile` `FileStream.cpp` → [RanSource/BugTrap/FileStream.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/FileStream.cpp)

- `ClCompile` `Globals.cpp` → [RanSource/BugTrap/Globals.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Globals.cpp)

- `ClCompile` `HexView.cpp` → [RanSource/BugTrap/HexView.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HexView.cpp)

- `ClCompile` `HyperLink.cpp` → [RanSource/BugTrap/HyperLink.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/HyperLink.cpp)

- `ClCompile` `ImageView.cpp` → [RanSource/BugTrap/ImageView.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ImageView.cpp)

- `ClCompile` `InMemLogFile.cpp` → [RanSource/BugTrap/InMemLogFile.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InMemLogFile.cpp)

- `ClCompile` `InputStream.cpp` → [RanSource/BugTrap/InputStream.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/InputStream.cpp)

- `ClCompile` `LayoutManager.cpp` → [RanSource/BugTrap/LayoutManager.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LayoutManager.cpp)

- `ClCompile` `LogFile.cpp` → [RanSource/BugTrap/LogFile.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogFile.cpp)

- `ClCompile` `LogStream.cpp` → [RanSource/BugTrap/LogStream.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/LogStream.cpp)

- `ClCompile` `MachineInfoDlg.cpp` → [RanSource/BugTrap/MachineInfoDlg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MachineInfoDlg.cpp)

- `ClCompile` `MachineStateDlg.cpp` → [RanSource/BugTrap/MachineStateDlg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MachineStateDlg.cpp)

- `ClCompile` `MainDlg.cpp` → [RanSource/BugTrap/MainDlg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MainDlg.cpp)

- `ClCompile` `MemStream.cpp` → [RanSource/BugTrap/MemStream.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.cpp)

- `ClCompile` `ModuleImportTable.cpp` → [RanSource/BugTrap/ModuleImportTable.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ModuleImportTable.cpp)

- `ClCompile` `NetThunks.cpp` → [RanSource/BugTrap/NetThunks.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/NetThunks.cpp)

- `ClCompile` `OutputStream.cpp` → [RanSource/BugTrap/OutputStream.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/OutputStream.cpp)

- `ClCompile` `PreviewDlg.cpp` → [RanSource/BugTrap/PreviewDlg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/PreviewDlg.cpp)

- `ClCompile` `ResManager.cpp` → [RanSource/BugTrap/ResManager.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ResManager.cpp)

- `ClCompile` `SendMailDlg.cpp` → [RanSource/BugTrap/SendMailDlg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SendMailDlg.cpp)

- `ClCompile` `SimpleDlg.cpp` → [RanSource/BugTrap/SimpleDlg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SimpleDlg.cpp)

- `ClCompile` `Splitter.cpp` → [RanSource/BugTrap/Splitter.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Splitter.cpp)

- `ClCompile` `StrHolder.cpp` → [RanSource/BugTrap/StrHolder.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrHolder.cpp)

- `ClCompile` `StrStream.cpp` → [RanSource/BugTrap/StrStream.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/StrStream.cpp)

- `ClCompile` `SymEngine.cpp` → [RanSource/BugTrap/SymEngine.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngine.cpp)

- `ClCompile` `SymEngineNet.cpp` → [RanSource/BugTrap/SymEngineNet.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/SymEngineNet.cpp)

- `ClCompile` `TextFormat.cpp` → [RanSource/BugTrap/TextFormat.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.cpp)

- `ClCompile` `TextLogFile.cpp` → [RanSource/BugTrap/TextLogFile.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextLogFile.cpp)

- `ClCompile` `TextView.cpp` → [RanSource/BugTrap/TextView.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextView.cpp)

- `ClCompile` `ThemeXP.cpp` → [RanSource/BugTrap/ThemeXP.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/ThemeXP.cpp)

- `ClCompile` `TransferProgressDlg.cpp` → [RanSource/BugTrap/TransferProgressDlg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TransferProgressDlg.cpp)

- `ClCompile` `WaitCursor.cpp` → [RanSource/BugTrap/WaitCursor.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitCursor.cpp)

- `ClCompile` `WaitDlg.cpp` → [RanSource/BugTrap/WaitDlg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/WaitDlg.cpp)

- `ClCompile` `XmlLogFile.cpp` → [RanSource/BugTrap/XmlLogFile.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlLogFile.cpp)

- `ClCompile` `XmlReader.cpp` → [RanSource/BugTrap/XmlReader.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlReader.cpp)

- `ClCompile` `XmlWriter.cpp` → [RanSource/BugTrap/XmlWriter.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/XmlWriter.cpp)

- `None` `..\BugTrap\BugTrap.vcxproj` → [RanSource/BugTrap/BugTrap.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.vcxproj)

- `None` `BugTrap.def` → [RanSource/BugTrap/BugTrap.def](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.def)

- `None` `res\KeyPair.snk` — unresolved/generated/external

- `None` `res\Upload.avi` → [RanSource/BugTrap/res/Upload.avi](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/res/Upload.avi)

- `ResourceCompile` `BugTrap.rc` → [RanSource/BugTrap/BugTrap.rc](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.rc)

- `Image` `res\Bug.ico` → [RanSource/BugTrap/res/Bug.ico](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/res/Bug.ico)

- `Image` `res\Checkmark.bmp` → [RanSource/BugTrap/res/Checkmark.bmp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/res/Checkmark.bmp)

- `Image` `res\ImageToolbar.bmp` → [RanSource/BugTrap/res/ImageToolbar.bmp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/res/ImageToolbar.bmp)

- `Image` `res\SortArrows.bmp` → [RanSource/BugTrap/res/SortArrows.bmp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/res/SortArrows.bmp)

- `ProjectReference` `..\Lib_ZLib\Lib_ZLib.vcxproj` → [RanSource/Lib_ZLib/Lib_ZLib.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/Lib_ZLib.vcxproj)
