# RanSource/Lib_Engine/Lib_Engine.vcxproj

Source: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)


## Build settings by configuration


### PropertyGroup `(all)`
- `WindowsTargetPlatformVersion`: `10.0`

### PropertyGroup `"<string>"=="<string>"`
- `ConfigurationType`: `StaticLibrary`
- `PlatformToolset`: `v143`
- `CharacterSet`: `MultiByte`
- `UseOfMfc`: `Dynamic`

### PropertyGroup `"<string>"=="<string>"`
- `ConfigurationType`: `StaticLibrary`
- `PlatformToolset`: `v143`
- `WholeProgramOptimization`: `false`
- `CharacterSet`: `MultiByte`
- `UseOfMfc`: `Dynamic`

### PropertyGroup `"<string>"=="<string>"`
- `OutDir`: `..\_Bin\Data`
- `IntDir`: `$(SolutionDir)_Build\$(Configuration)\$(ProjectName)\`
- `TargetName`: `Lib_Engine`

### PropertyGroup `"<string>"=="<string>"`
- `OutDir`: `..\_Bin\Data`
- `IntDir`: `$(SolutionDir)_Build\$(Configuration)\$(ProjectName)\`
- `TargetName`: `EngineD`

### ItemDefinitionGroup `"<string>"=="<string>"`
- `PrecompiledHeader`: `Use`
- `Optimization`: `MaxSpeed`
- `PreprocessorDefinitions`: `WIN32;NDEBUG;_LIB;%(PreprocessorDefinitions)`
- `PrecompiledHeaderFile`: `stdafx.h`
- `AdditionalIncludeDirectories`: `./;./Common;./DxCommon;./DxCommon9;./DxEffect;./DxEffect/Char;./DxEffect/EffAni;./DxEffect/EffKeep;./DxEffect/EffProj;./DxEffect/Single;./DxFrame;./DxOctree;./Meshs;./DxSound;./G-Logic;./GUInterface;./Hash;./NaviMesh;./TextTexture;./Utils;../Lib_Helper;../Lib_ClientUI/Interface;../Tik/DXInclude;../Tik/DXLib;../Tik/Include;../Tik/Library;../Tik/TbbLib;../Tik/Lua`
- `SubSystem`: `Windows`

### ItemDefinitionGroup `"<string>"=="<string>"`
- `PrecompiledHeader`: `Use`
- `Optimization`: `Disabled`
- `PreprocessorDefinitions`: `WIN32;_DEBUG;_LIB;%(PreprocessorDefinitions)`
- `PrecompiledHeaderFile`: `stdafx.h`
- `AdditionalIncludeDirectories`: `./;./Sources;./Sources/Common;./Sources/DxCommon;./Sources/DxCommon9;./Sources/DxEffect;./Sources/DxOctree;./Sources/Meshs;./Sources/DxTools;./Sources/G-Logic;./Sources/Hash;./Sources/NaviMesh;./Sources/TextTexture;../Lib_EngineSound/Sources;../Lib_Helper/Sources;../Lib_Helper/Sources/DaumParam;../Lib_Helper/Sources/ExLibs;../Lib_Helper/Sources/RanOnlineLanchClipboard;../Tik/common;../Tik/directx`
- `SubSystem`: `Windows`

### ItemGroup `(all)`
- `PrecompiledHeader`: `Create`
- `PrecompiledHeader`: `Create`


## Project membership and references


- `ProjectConfiguration` `Debug\|Win32`

- `ProjectConfiguration` `Release\|Win32`

- `ClInclude` `Common\ByteCrypt.h` → [RanSource/Lib_Engine/Common/ByteCrypt.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/ByteCrypt.h)

- `ClInclude` `Common\ByteCryptDef.h` → [RanSource/Lib_Engine/Common/ByteCryptDef.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/ByteCryptDef.h)

- `ClInclude` `Common\ByteCryptDefVer1.h` → [RanSource/Lib_Engine/Common/ByteCryptDefVer1.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/ByteCryptDefVer1.h)

- `ClInclude` `Common\ByteCryptDefVer2.h` → [RanSource/Lib_Engine/Common/ByteCryptDefVer2.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/ByteCryptDefVer2.h)

- `ClInclude` `Common\lua_tinker.h` → [RanSource/Lib_Engine/Common/lua_tinker.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h)

- `ClInclude` `Common\XMLEncrypt.h` → [RanSource/Lib_Engine/Common/XMLEncrypt.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/XMLEncrypt.h)

- `ClInclude` `Crypt.h` → [RanSource/Lib_Engine/Crypt.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Crypt.h)

- `ClInclude` `DxCommon\bmp2jpeg.h` → [RanSource/Lib_Engine/DxCommon/bmp2jpeg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/bmp2jpeg.h)

- `ClInclude` `DxCommon\MemoryXFile.h` → [RanSource/Lib_Engine/DxCommon/MemoryXFile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/MemoryXFile.h)

- `ClInclude` `DxCommon\PreProcessor.h` → [RanSource/Lib_Engine/DxCommon/PreProcessor.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/PreProcessor.h)

- `ClInclude` `DxEffect\Char\DxEffCharAroundEff.h` → [RanSource/Lib_Engine/DxEffect/Char/DxEffCharAroundEff.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharAroundEff.h)

- `ClInclude` `DxEffect\Char\DxEffSelfEffect.h` → [RanSource/Lib_Engine/DxEffect/Char/DxEffSelfEffect.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffSelfEffect.h)

- `ClInclude` `DxEffect\DxTexEffVisualMaterial.h` → [RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.h)

- `ClInclude` `DxEffect\Single\DxEffExtra.h` → [RanSource/Lib_Engine/DxEffect/Single/DxEffExtra.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffExtra.h)

- `ClInclude` `GUInterface\BasicButtonRadio.h` → [RanSource/Lib_Engine/GUInterface/BasicButtonRadio.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/BasicButtonRadio.h)

- `ClInclude` `GUInterface\BasicButtonText.h` → [RanSource/Lib_Engine/GUInterface/BasicButtonText.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/BasicButtonText.h)

- `ClInclude` `GUInterface\Cursor.h` → [RanSource/Lib_Engine/GUInterface/Cursor.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/Cursor.h)

- `ClInclude` `GUInterface\GameTextLoader.h` → [RanSource/Lib_Engine/GUInterface/GameTextLoader.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/GameTextLoader.h)

- `ClInclude` `GUInterface\InterfaceCfg.h` → [RanSource/Lib_Engine/GUInterface/InterfaceCfg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.h)

- `ClInclude` `GUInterface\InterfaceCfgXml.h` → [RanSource/Lib_Engine/GUInterface/InterfaceCfgXml.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfgXml.h)

- `ClInclude` `GUInterface\ListXML.h` → [RanSource/Lib_Engine/GUInterface/ListXML.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/ListXML.h)

- `ClInclude` `GUInterface\PositionKeeper.h` → [RanSource/Lib_Engine/GUInterface/PositionKeeper.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/PositionKeeper.h)

- `ClInclude` `GUInterface\RanXML.h` → [RanSource/Lib_Engine/GUInterface/RanXML.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/RanXML.h)

- `ClInclude` `GUInterface\RanXMLParser.h` → [RanSource/Lib_Engine/GUInterface/RanXMLParser.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/RanXMLParser.h)

- `ClInclude` `GUInterface\tinyxml.h` → [RanSource/Lib_Engine/GUInterface/tinyxml.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.h)

- `ClInclude` `GUInterface\UIControl.h` → [RanSource/Lib_Engine/GUInterface/UIControl.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.h)

- `ClInclude` `GUInterface\UIControlContainer.h` → [RanSource/Lib_Engine/GUInterface/UIControlContainer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlContainer.h)

- `ClInclude` `GUInterface\UIControlDefine.h` → [RanSource/Lib_Engine/GUInterface/UIControlDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlDefine.h)

- `ClInclude` `GUInterface\UIControlMessage.h` → [RanSource/Lib_Engine/GUInterface/UIControlMessage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.h)

- `ClInclude` `GUInterface\UIDataType.h` → [RanSource/Lib_Engine/GUInterface/UIDataType.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h)

- `ClInclude` `GUInterface\UIDebugSet.h` → [RanSource/Lib_Engine/GUInterface/UIDebugSet.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDebugSet.h)

- `ClInclude` `GUInterface\UIFocusContainer.h` → [RanSource/Lib_Engine/GUInterface/UIFocusContainer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIFocusContainer.h)

- `ClInclude` `GUInterface\UIGroup.h` → [RanSource/Lib_Engine/GUInterface/UIGroup.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIGroup.h)

- `ClInclude` `GUInterface\UIKeyCheck.h` → [RanSource/Lib_Engine/GUInterface/UIKeyCheck.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIKeyCheck.h)

- `ClInclude` `GUInterface\UIMan.h` → [RanSource/Lib_Engine/GUInterface/UIMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIMan.h)

- `ClInclude` `GUInterface\UIMessageQueue.h` → [RanSource/Lib_Engine/GUInterface/UIMessageQueue.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIMessageQueue.h)

- `ClInclude` `GUInterface\UIRenderQueue.h` → [RanSource/Lib_Engine/GUInterface/UIRenderQueue.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIRenderQueue.h)

- `ClInclude` `GUInterface\UITextUtil.h` → [RanSource/Lib_Engine/GUInterface/UITextUtil.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UITextUtil.h)

- `ClInclude` `Hash\Common.h` → [RanSource/Lib_Engine/Hash/Common.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Hash/Common.h)

- `ClInclude` `Hash\MD52.h` → [RanSource/Lib_Engine/Hash/MD52.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Hash/MD52.h)

- `ClInclude` `Meshs\DxAttBone.h` → [RanSource/Lib_Engine/Meshs/DxAttBone.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBone.h)

- `ClInclude` `Meshs\DxAttBoneData.h` → [RanSource/Lib_Engine/Meshs/DxAttBoneData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneData.h)

- `ClInclude` `Meshs\DxAttBoneLink.h` → [RanSource/Lib_Engine/Meshs/DxAttBoneLink.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneLink.h)

- `ClInclude` `Meshs\DxAttBoneRender.h` → [RanSource/Lib_Engine/Meshs/DxAttBoneRender.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.h)

- `ClInclude` `Meshs\DxBoneCollector.h` → [RanSource/Lib_Engine/Meshs/DxBoneCollector.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxBoneCollector.h)

- `ClInclude` `Meshs\DxSkinPieceMaterial.h` → [RanSource/Lib_Engine/Meshs/DxSkinPieceMaterial.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinPieceMaterial.h)

- `ClInclude` `Meshs\DxSTrace.h` → [RanSource/Lib_Engine/Meshs/DxSTrace.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSTrace.h)

- `ClInclude` `Meshs\DxUserSlot.h` → [RanSource/Lib_Engine/Meshs/DxUserSlot.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxUserSlot.h)

- `ClInclude` `Meshs\DxVehicle.h` → [RanSource/Lib_Engine/Meshs/DxVehicle.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxVehicle.h)

- `ClInclude` `Meshs\DxVehicleData.h` → [RanSource/Lib_Engine/Meshs/DxVehicleData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxVehicleData.h)

- `ClInclude` `Meshs\SAnimationInfo.h` → [RanSource/Lib_Engine/Meshs/SAnimationInfo.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.h)

- `ClInclude` `stdafx.h` → [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h)

- `ClInclude` `Common\basestream.h` → [RanSource/Lib_Engine/Common/basestream.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/basestream.h)

- `ClInclude` `Common\BaseString.h` → [RanSource/Lib_Engine/Common/BaseString.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/BaseString.h)

- `ClInclude` `Common\BugTrapStr.h` → [RanSource/Lib_Engine/Common/BugTrapStr.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/BugTrapStr.h)

- `ClInclude` `Common\ByteStream.h` → [RanSource/Lib_Engine/Common/ByteStream.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/ByteStream.h)

- `ClInclude` `Common\CFileFind.h` → [RanSource/Lib_Engine/Common/CFileFind.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/CFileFind.h)

- `ClInclude` `Common\charset.h` → [RanSource/Lib_Engine/Common/charset.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/charset.h)

- `ClInclude` `Common\CList.h` → [RanSource/Lib_Engine/Common/CList.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/CList.h)

- `ClInclude` `Common\cmacro.h` → [RanSource/Lib_Engine/Common/cmacro.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/cmacro.h)

- `ClInclude` `Common\CMemPool.h` → [RanSource/Lib_Engine/Common/CMemPool.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/CMemPool.h)

- `ClInclude` `Common\CommonWeb.h` → [RanSource/Lib_Engine/Common/CommonWeb.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/CommonWeb.h)

- `ClInclude` `Common\CompByte.h` → [RanSource/Lib_Engine/Common/CompByte.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/CompByte.h)

- `ClInclude` `Common\creportfiles.h` → [RanSource/Lib_Engine/Common/creportfiles.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/creportfiles.h)

- `ClInclude` `Common\DoubleBuffering.h` → [RanSource/Lib_Engine/Common/DoubleBuffering.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DoubleBuffering.h)

- `ClInclude` `Common\DXInputString.h` → [RanSource/Lib_Engine/Common/DXInputString.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.h)

- `ClInclude` `Common\gassert.h` → [RanSource/Lib_Engine/Common/gassert.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/gassert.h)

- `ClInclude` `Common\gltexfile.h` → [RanSource/Lib_Engine/Common/gltexfile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/gltexfile.h)

- `ClInclude` `Common\IMEEdit.h` → [RanSource/Lib_Engine/Common/IMEEdit.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.h)

- `ClInclude` `Common\IniLoader.h` → [RanSource/Lib_Engine/Common/IniLoader.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IniLoader.h)

- `ClInclude` `Common\Method.h` → [RanSource/Lib_Engine/Common/Method.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Method.h)

- `ClInclude` `Common\profile.h` → [RanSource/Lib_Engine/Common/profile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h)

- `ClInclude` `Common\Rijndael.h` → [RanSource/Lib_Engine/Common/Rijndael.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Rijndael.h)

- `ClInclude` `Common\seqrandom.h` → [RanSource/Lib_Engine/Common/seqrandom.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/seqrandom.h)

- `ClInclude` `Common\SerialFile.h` → [RanSource/Lib_Engine/Common/SerialFile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SerialFile.h)

- `ClInclude` `Common\SerialMemory.h` → [RanSource/Lib_Engine/Common/SerialMemory.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SerialMemory.h)

- `ClInclude` `Common\SFileSystem.h` → [RanSource/Lib_Engine/Common/SFileSystem.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.h)

- `ClInclude` `Common\SHA.H` → [RanSource/Lib_Engine/Common/SHA.H](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.H)

- `ClInclude` `Common\StlFunctions.h` → [RanSource/Lib_Engine/Common/StlFunctions.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StlFunctions.h)

- `ClInclude` `Common\StringFile.h` → [RanSource/Lib_Engine/Common/StringFile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringFile.h)

- `ClInclude` `Common\StringMemory.h` → [RanSource/Lib_Engine/Common/StringMemory.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringMemory.h)

- `ClInclude` `Common\StringUtils.h` → [RanSource/Lib_Engine/Common/StringUtils.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.h)

- `ClInclude` `Common\SUBPATH.h` → [RanSource/Lib_Engine/Common/SUBPATH.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SUBPATH.h)

- `ClInclude` `Common\Unzipper.h` → [RanSource/Lib_Engine/Common/Unzipper.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.h)

- `ClInclude` `DxCommon9\dxstdafx.h` → [RanSource/Lib_Engine/DxCommon9/dxstdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/dxstdafx.h)

- `ClInclude` `DxCommon9\DXUT.h` → [RanSource/Lib_Engine/DxCommon9/DXUT.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.h)

- `ClInclude` `DxCommon9\DXUTenum.h` → [RanSource/Lib_Engine/DxCommon9/DXUTenum.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTenum.h)

- `ClInclude` `DxCommon9\DXUTgui.h` → [RanSource/Lib_Engine/DxCommon9/DXUTgui.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h)

- `ClInclude` `DxCommon9\DXUTMesh.h` → [RanSource/Lib_Engine/DxCommon9/DXUTMesh.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.h)

- `ClInclude` `DxCommon9\DXUTmisc.h` → [RanSource/Lib_Engine/DxCommon9/DXUTmisc.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.h)

- `ClInclude` `DxCommon9\getdxver.h` → [RanSource/Lib_Engine/DxCommon9/getdxver.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/getdxver.h)

- `ClInclude` `DxFrame\d3dapp.h` → [RanSource/Lib_Engine/DxFrame/d3dapp.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.h)

- `ClInclude` `DxFrame\dsutil.h` → [RanSource/Lib_Engine/DxFrame/dsutil.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.h)

- `ClInclude` `DxFrame\dxutil.h` → [RanSource/Lib_Engine/DxFrame/dxutil.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dxutil.h)

- `ClInclude` `DxFrame\xrmxftmpl.h` → [RanSource/Lib_Engine/DxFrame/xrmxftmpl.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/xrmxftmpl.h)

- `ClInclude` `DxEffect\EffAni\DxEffAni.h` → [RanSource/Lib_Engine/DxEffect/EffAni/DxEffAni.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAni.h)

- `ClInclude` `DxEffect\EffAni\DxEffAniFaceOff.h` → [RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.h)

- `ClInclude` `DxEffect\EffAni\DxEffAniGhosting.h` → [RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.h)

- `ClInclude` `DxEffect\EffAni\DxEffAniPlayer.h` → [RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniPlayer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniPlayer.h)

- `ClInclude` `DxEffect\EffAni\DxEffAniSingle.h` → [RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniSingle.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniSingle.h)

- `ClInclude` `DxEffect\EffAni\DxEffAniTrace.h` → [RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniTrace.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniTrace.h)

- `ClInclude` `DxEffect\Char\DxEffChar.h` → [RanSource/Lib_Engine/DxEffect/Char/DxEffChar.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffChar.h)

- `ClInclude` `DxEffect\Char\DxEffCharAlpha.h` → [RanSource/Lib_Engine/DxEffect/Char/DxEffCharAlpha.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharAlpha.h)

- `ClInclude` `DxEffect\Char\DxEffCharAmbient.h` → [RanSource/Lib_Engine/DxEffect/Char/DxEffCharAmbient.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharAmbient.h)

- `ClInclude` `DxEffect\Char\DxEffCharArrow.h` → [RanSource/Lib_Engine/DxEffect/Char/DxEffCharArrow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharArrow.h)

- `ClInclude` `DxEffect\Char\DxEffCharAttribute.h` → [RanSource/Lib_Engine/DxEffect/Char/DxEffCharAttribute.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharAttribute.h)

- `ClInclude` `DxEffect\Char\DxEffCharBlur.h` → [RanSource/Lib_Engine/DxEffect/Char/DxEffCharBlur.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBlur.h)

- `ClInclude` `DxEffect\Char\DxEffCharBoneListEff.h` → [RanSource/Lib_Engine/DxEffect/Char/DxEffCharBoneListEff.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBoneListEff.h)

- `ClInclude` `DxEffect\Char\DxEffCharBonePosEff.h` → [RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.h)

- `ClInclude` `DxEffect\Char\DxEffCharCloneBlur.h` → [RanSource/Lib_Engine/DxEffect/Char/DxEffCharCloneBlur.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharCloneBlur.h)

- `ClInclude` `DxEffect\Char\DxEffCharData.h` → [RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h)

- `ClInclude` `DxEffect\Char\DxEffCharDot3.h` → [RanSource/Lib_Engine/DxEffect/Char/DxEffCharDot3.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharDot3.h)

- `ClInclude` `DxEffect\Char\DxEffCharDust.h` → [RanSource/Lib_Engine/DxEffect/Char/DxEffCharDust.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharDust.h)

- `ClInclude` `DxEffect\Char\DxEffCharEmit.h` → [RanSource/Lib_Engine/DxEffect/Char/DxEffCharEmit.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharEmit.h)

- `ClInclude` `DxEffect\Char\DxEffCharGhosting.h` → [RanSource/Lib_Engine/DxEffect/Char/DxEffCharGhosting.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharGhosting.h)

- `ClInclude` `DxEffect\Char\DxEffCharLevel.h` → [RanSource/Lib_Engine/DxEffect/Char/DxEffCharLevel.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLevel.h)

- `ClInclude` `DxEffect\Char\DxEffCharLine2BoneEff.h` → [RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.h)

- `ClInclude` `DxEffect\Char\DxEffCharMark.h` → [RanSource/Lib_Engine/DxEffect/Char/DxEffCharMark.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharMark.h)

- `ClInclude` `DxEffect\Char\DxEffCharMultiTex.h` → [RanSource/Lib_Engine/DxEffect/Char/DxEffCharMultiTex.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharMultiTex.h)

- `ClInclude` `DxEffect\Char\DxEffCharNeon.h` → [RanSource/Lib_Engine/DxEffect/Char/DxEffCharNeon.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharNeon.h)

- `ClInclude` `DxEffect\Char\DxEffCharNoAlpha.h` → [RanSource/Lib_Engine/DxEffect/Char/DxEffCharNoAlpha.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharNoAlpha.h)

- `ClInclude` `DxEffect\Char\DxEffCharNormal.h` → [RanSource/Lib_Engine/DxEffect/Char/DxEffCharNormal.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharNormal.h)

- `ClInclude` `DxEffect\Char\DxEffCharParticle.h` → [RanSource/Lib_Engine/DxEffect/Char/DxEffCharParticle.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharParticle.h)

- `ClInclude` `DxEffect\Char\DxEffCharReflection2.h` → [RanSource/Lib_Engine/DxEffect/Char/DxEffCharReflection2.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharReflection2.h)

- `ClInclude` `DxEffect\Char\DxEffCharShock.h` → [RanSource/Lib_Engine/DxEffect/Char/DxEffCharShock.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharShock.h)

- `ClInclude` `DxEffect\Char\DxEffCharSingle.h` → [RanSource/Lib_Engine/DxEffect/Char/DxEffCharSingle.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharSingle.h)

- `ClInclude` `DxEffect\Char\DxEffCharSpecular.h` → [RanSource/Lib_Engine/DxEffect/Char/DxEffCharSpecular.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharSpecular.h)

- `ClInclude` `DxEffect\Char\DxEffCharSpecular2.h` → [RanSource/Lib_Engine/DxEffect/Char/DxEffCharSpecular2.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharSpecular2.h)

- `ClInclude` `DxEffect\Char\DxEffCharTexDiff.h` → [RanSource/Lib_Engine/DxEffect/Char/DxEffCharTexDiff.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharTexDiff.h)

- `ClInclude` `DxEffect\DxEffCharToon.h` — unresolved/generated/external

- `ClInclude` `DxEffect\Char\DxEffCharUserColor.h` → [RanSource/Lib_Engine/DxEffect/Char/DxEffCharUserColor.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharUserColor.h)

- `ClInclude` `DxEffect\Single\DxEffectBlurSys.h` → [RanSource/Lib_Engine/DxEffect/Single/DxEffectBlurSys.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectBlurSys.h)

- `ClInclude` `DxEffect\Single\DxEffectCamera.h` → [RanSource/Lib_Engine/DxEffect/Single/DxEffectCamera.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectCamera.h)

- `ClInclude` `DxEffect\DxEffectCloth.h` → [RanSource/Lib_Engine/DxEffect/DxEffectCloth.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.h)

- `ClInclude` `DxEffect\Single\DxEffectDecal.h` → [RanSource/Lib_Engine/DxEffect/Single/DxEffectDecal.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectDecal.h)

- `ClInclude` `DxEffect\DxEffectDefine.h` → [RanSource/Lib_Engine/DxEffect/DxEffectDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectDefine.h)

- `ClInclude` `DxEffect\DxEffectDot3.h` → [RanSource/Lib_Engine/DxEffect/DxEffectDot3.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectDot3.h)

- `ClInclude` `DxEffect\DxEffectFrame.h` → [RanSource/Lib_Engine/DxEffect/DxEffectFrame.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectFrame.h)

- `ClInclude` `DxEffect\DxEffectFur.h` → [RanSource/Lib_Engine/DxEffect/DxEffectFur.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectFur.h)

- `ClInclude` `DxEffect\DxEffectGlow.h` → [RanSource/Lib_Engine/DxEffect/DxEffectGlow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectGlow.h)

- `ClInclude` `DxEffect\DxEffectGrass.h` → [RanSource/Lib_Engine/DxEffect/DxEffectGrass.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectGrass.h)

- `ClInclude` `DxEffect\Single\DxEffectGround.h` → [RanSource/Lib_Engine/DxEffect/Single/DxEffectGround.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectGround.h)

- `ClInclude` `DxEffect\Single\DxEffectLighting.h` → [RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.h)

- `ClInclude` `DxEffect\DxEffectLightMap.h` → [RanSource/Lib_Engine/DxEffect/DxEffectLightMap.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectLightMap.h)

- `ClInclude` `DxEffect\DxEffectMan.h` → [RanSource/Lib_Engine/DxEffect/DxEffectMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMan.h)

- `ClInclude` `DxEffect\Single\DxEffectMesh.h` → [RanSource/Lib_Engine/DxEffect/Single/DxEffectMesh.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectMesh.h)

- `ClInclude` `DxEffect\Single\DxEffectMoveRotate.h` → [RanSource/Lib_Engine/DxEffect/Single/DxEffectMoveRotate.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectMoveRotate.h)

- `ClInclude` `DxEffect\Single\DxEffectMoveTarget.h` → [RanSource/Lib_Engine/DxEffect/Single/DxEffectMoveTarget.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectMoveTarget.h)

- `ClInclude` `DxEffect\DxEffectMultiTex.h` → [RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.h)

- `ClInclude` `DxEffect\DxEffectNature.h` → [RanSource/Lib_Engine/DxEffect/DxEffectNature.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectNature.h)

- `ClInclude` `DxEffect\DxEffectNeon.h` → [RanSource/Lib_Engine/DxEffect/DxEffectNeon.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectNeon.h)

- `ClInclude` `DxEffect\Single\DxEffectParticleSys.h` → [RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h)

- `ClInclude` `DxEffect\Single\DxEffectPointLight.h` → [RanSource/Lib_Engine/DxEffect/Single/DxEffectPointLight.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectPointLight.h)

- `ClInclude` `DxEffect\DxEffectRainDrop.h` → [RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.h)

- `ClInclude` `DxEffect\DxEffectReflect.h` → [RanSource/Lib_Engine/DxEffect/DxEffectReflect.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectReflect.h)

- `ClInclude` `DxEffect\DxEffectRender.h` → [RanSource/Lib_Engine/DxEffect/DxEffectRender.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRender.h)

- `ClInclude` `DxEffect\DxEffectRenderState.h` → [RanSource/Lib_Engine/DxEffect/DxEffectRenderState.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRenderState.h)

- `ClInclude` `DxEffect\DxEffectRiver.h` → [RanSource/Lib_Engine/DxEffect/DxEffectRiver.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiver.h)

- `ClInclude` `DxEffect\Single\DxEffectSequence.h` → [RanSource/Lib_Engine/DxEffect/Single/DxEffectSequence.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectSequence.h)

- `ClInclude` `DxEffect\DxEffectShadow.h` → [RanSource/Lib_Engine/DxEffect/DxEffectShadow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.h)

- `ClInclude` `DxEffect\DxEffectShadowLow.h` → [RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.h)

- `ClInclude` `DxEffect\Single\DxEffectSingleType.h` → [RanSource/Lib_Engine/DxEffect/Single/DxEffectSingleType.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectSingleType.h)

- `ClInclude` `DxEffect\Single\DxEffectSkinMesh.h` → [RanSource/Lib_Engine/DxEffect/Single/DxEffectSkinMesh.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectSkinMesh.h)

- `ClInclude` `DxEffect\DxEffectSpecReflect.h` → [RanSource/Lib_Engine/DxEffect/DxEffectSpecReflect.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpecReflect.h)

- `ClInclude` `DxEffect\DxEffectSpecular.h` → [RanSource/Lib_Engine/DxEffect/DxEffectSpecular.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpecular.h)

- `ClInclude` `DxEffect\DxEffectSpecular2.h` → [RanSource/Lib_Engine/DxEffect/DxEffectSpecular2.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpecular2.h)

- `ClInclude` `DxEffect\DxEffectSpore.h` → [RanSource/Lib_Engine/DxEffect/DxEffectSpore.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.h)

- `ClInclude` `DxEffect\DxEffectTiling.h` → [RanSource/Lib_Engine/DxEffect/DxEffectTiling.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.h)

- `ClInclude` `DxEffect\DxEffectToon.h` → [RanSource/Lib_Engine/DxEffect/DxEffectToon.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectToon.h)

- `ClInclude` `DxEffect\DxEffectWater.h` → [RanSource/Lib_Engine/DxEffect/DxEffectWater.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater.h)

- `ClInclude` `DxEffect\DxEffectWater2.h` → [RanSource/Lib_Engine/DxEffect/DxEffectWater2.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.h)

- `ClInclude` `DxEffect\DxEffectWaterLight.h` → [RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.h)

- `ClInclude` `DxEffect\Single\DxEffectWave.h` → [RanSource/Lib_Engine/DxEffect/Single/DxEffectWave.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectWave.h)

- `ClInclude` `DxEffect\Single\DxEffGroupPlayer.h` → [RanSource/Lib_Engine/DxEffect/Single/DxEffGroupPlayer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffGroupPlayer.h)

- `ClInclude` `DxEffect\EffKeep\DxEffKeep.h` → [RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h)

- `ClInclude` `DxEffect\EffKeep\DxEffKeepCTColor.h` → [RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepCTColor.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepCTColor.h)

- `ClInclude` `DxEffect\EffKeep\DxEffKeepCTEdge.h` → [RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepCTEdge.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepCTEdge.h)

- `ClInclude` `DxEffect\EffKeep\DxEffKeepCTShade.h` → [RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepCTShade.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepCTShade.h)

- `ClInclude` `DxEffect\Single\DxEffKeepPlayer.h` — unresolved/generated/external

- `ClInclude` `DxEffect\Single\DxEffMemPool.h` → [RanSource/Lib_Engine/DxEffect/Single/DxEffMemPool.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffMemPool.h)

- `ClInclude` `DxEffect\EffProj\DxEffProj.h` → [RanSource/Lib_Engine/DxEffect/EffProj/DxEffProj.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffProj/DxEffProj.h)

- `ClInclude` `DxEffect\EffProj\DxEffProjGetItem.h` → [RanSource/Lib_Engine/DxEffect/EffProj/DxEffProjGetItem.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffProj/DxEffProjGetItem.h)

- `ClInclude` `DxEffect\EffProj\DxEffProjSpeed.h` → [RanSource/Lib_Engine/DxEffect/EffProj/DxEffProjSpeed.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffProj/DxEffProjSpeed.h)

- `ClInclude` `DxEffect\Single\DxEffSingle.h` → [RanSource/Lib_Engine/DxEffect/Single/DxEffSingle.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffSingle.h)

- `ClInclude` `DxEffect\Single\DxEffSingleMan.h` → [RanSource/Lib_Engine/DxEffect/Single/DxEffSingleMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffSingleMan.h)

- `ClInclude` `DxEffect\Single\DxEffSinglePropGMan.h` → [RanSource/Lib_Engine/DxEffect/Single/DxEffSinglePropGMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffSinglePropGMan.h)

- `ClInclude` `DxEffect\DxFrameAni.h` → [RanSource/Lib_Engine/DxEffect/DxFrameAni.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.h)

- `ClInclude` `DxEffect\DxFrameAniMan.h` → [RanSource/Lib_Engine/DxEffect/DxFrameAniMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAniMan.h)

- `ClInclude` `DxEffect\DxLoadShader.h` → [RanSource/Lib_Engine/DxEffect/DxLoadShader.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxLoadShader.h)

- `ClInclude` `DxEffect\DxMapBlend.h` → [RanSource/Lib_Engine/DxEffect/DxMapBlend.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h)

- `ClInclude` `DxEffect\DxMapEditMan.h` → [RanSource/Lib_Engine/DxEffect/DxMapEditMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.h)

- `ClInclude` `DxEffect\DxPiece.h` → [RanSource/Lib_Engine/DxEffect/DxPiece.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.h)

- `ClInclude` `DxEffect\DxPieceContainer.h` → [RanSource/Lib_Engine/DxEffect/DxPieceContainer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPieceContainer.h)

- `ClInclude` `DxEffect\DxPieceEff.h` → [RanSource/Lib_Engine/DxEffect/DxPieceEff.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPieceEff.h)

- `ClInclude` `DxEffect\DxPieceEffMan.h` → [RanSource/Lib_Engine/DxEffect/DxPieceEffMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPieceEffMan.h)

- `ClInclude` `DxEffect\DxPieceManager.h` → [RanSource/Lib_Engine/DxEffect/DxPieceManager.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPieceManager.h)

- `ClInclude` `DxEffect\DxPieceMorph.h` → [RanSource/Lib_Engine/DxEffect/DxPieceMorph.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPieceMorph.h)

- `ClInclude` `DxEffect\DxPieceStaticAni.h` → [RanSource/Lib_Engine/DxEffect/DxPieceStaticAni.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPieceStaticAni.h)

- `ClInclude` `DxEffect\DxPieceTexEff.h` → [RanSource/Lib_Engine/DxEffect/DxPieceTexEff.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPieceTexEff.h)

- `ClInclude` `DxEffect\DxStaticMesh.h` → [RanSource/Lib_Engine/DxEffect/DxStaticMesh.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMesh.h)

- `ClInclude` `DxEffect\DxStaticMeshThread.h` → [RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.h)

- `ClInclude` `DxEffect\DxStaticPisMan.h` → [RanSource/Lib_Engine/DxEffect/DxStaticPisMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.h)

- `ClInclude` `DxEffect\DxTexEff.h` → [RanSource/Lib_Engine/DxEffect/DxTexEff.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEff.h)

- `ClInclude` `DxEffect\DxTexEffDiffuse.h` → [RanSource/Lib_Engine/DxEffect/DxTexEffDiffuse.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffDiffuse.h)

- `ClInclude` `DxEffect\DxTexEffFlowUV.h` → [RanSource/Lib_Engine/DxEffect/DxTexEffFlowUV.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffFlowUV.h)

- `ClInclude` `DxEffect\DxTexEffMan.h` → [RanSource/Lib_Engine/DxEffect/DxTexEffMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffMan.h)

- `ClInclude` `DxEffect\DxTexEffRotate.h` → [RanSource/Lib_Engine/DxEffect/DxTexEffRotate.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffRotate.h)

- `ClInclude` `DxEffect\DxTexEffSpecular.h` → [RanSource/Lib_Engine/DxEffect/DxTexEffSpecular.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffSpecular.h)

- `ClInclude` `DxEffect\DxTextureEff.h` → [RanSource/Lib_Engine/DxEffect/DxTextureEff.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTextureEff.h)

- `ClInclude` `DxEffect\DxTextureEffMan.h` → [RanSource/Lib_Engine/DxEffect/DxTextureEffMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTextureEffMan.h)

- `ClInclude` `DxEffect\ShaderConstant.h` → [RanSource/Lib_Engine/DxEffect/ShaderConstant.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/ShaderConstant.h)

- `ClInclude` `DxEffect\TextureSetDXT.h` → [RanSource/Lib_Engine/DxEffect/TextureSetDXT.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/TextureSetDXT.h)

- `ClInclude` `DxOctree\CollisionContainer.h` → [RanSource/Lib_Engine/DxOctree/CollisionContainer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/CollisionContainer.h)

- `ClInclude` `DxOctree\CollisionMap.h` → [RanSource/Lib_Engine/DxOctree/CollisionMap.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/CollisionMap.h)

- `ClInclude` `DxOctree\CollisionMapCell.h` → [RanSource/Lib_Engine/DxOctree/CollisionMapCell.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/CollisionMapCell.h)

- `ClInclude` `DxOctree\DxLandDef.h` → [RanSource/Lib_Engine/DxOctree/DxLandDef.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxLandDef.h)

- `ClInclude` `DxOctree\DXLANDEFF.h` → [RanSource/Lib_Engine/DxOctree/DXLANDEFF.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.h)

- `ClInclude` `DxOctree\DxLandGateMan.h` → [RanSource/Lib_Engine/DxOctree/DxLandGateMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxLandGateMan.h)

- `ClInclude` `DxOctree\DxLandMan.h` → [RanSource/Lib_Engine/DxOctree/DxLandMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxLandMan.h)

- `ClInclude` `DxOctree\DXLANDSKINOBJ.h` → [RanSource/Lib_Engine/DxOctree/DXLANDSKINOBJ.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDSKINOBJ.h)

- `ClInclude` `DxOctree\DxOctree.h` → [RanSource/Lib_Engine/DxOctree/DxOctree.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctree.h)

- `ClInclude` `DxOctree\DxOctreeMesh.h` → [RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.h)

- `ClInclude` `DxOctree\DxSetLandMan.h` → [RanSource/Lib_Engine/DxOctree/DxSetLandMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.h)

- `ClInclude` `Meshs\DxAniBoneScale.h` → [RanSource/Lib_Engine/Meshs/DxAniBoneScale.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAniBoneScale.h)

- `ClInclude` `Meshs\DxAniKeys.h` → [RanSource/Lib_Engine/Meshs/DxAniKeys.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAniKeys.h)

- `ClInclude` `Meshs\DxAnimationManager.h` → [RanSource/Lib_Engine/Meshs/DxAnimationManager.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAnimationManager.h)

- `ClInclude` `Meshs\DxCharPart.h` → [RanSource/Lib_Engine/Meshs/DxCharPart.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxCharPart.h)

- `ClInclude` `Meshs\DxDecal.h` → [RanSource/Lib_Engine/Meshs/DxDecal.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.h)

- `ClInclude` `Meshs\DxFrameMesh.h` → [RanSource/Lib_Engine/Meshs/DxFrameMesh.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxFrameMesh.h)

- `ClInclude` `Meshs\DxMaterial.h` → [RanSource/Lib_Engine/Meshs/DxMaterial.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.h)

- `ClInclude` `Meshs\DxMaterialHLSL.h` → [RanSource/Lib_Engine/Meshs/DxMaterialHLSL.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.h)

- `ClInclude` `Meshs\DxPieceDefine.h` → [RanSource/Lib_Engine/Meshs/DxPieceDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxPieceDefine.h)

- `ClInclude` `Meshs\DxReplaceContainer.h` → [RanSource/Lib_Engine/Meshs/DxReplaceContainer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.h)

- `ClInclude` `Meshs\DxSimpleMeshMan.h` → [RanSource/Lib_Engine/Meshs/DxSimpleMeshMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSimpleMeshMan.h)

- `ClInclude` `Meshs\DxSkinAniControl.h` → [RanSource/Lib_Engine/Meshs/DxSkinAniControl.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.h)

- `ClInclude` `Meshs\DxSkinAniMan.h` → [RanSource/Lib_Engine/Meshs/DxSkinAniMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniMan.h)

- `ClInclude` `Meshs\DxSkinChar.h` → [RanSource/Lib_Engine/Meshs/DxSkinChar.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinChar.h)

- `ClInclude` `Meshs\DxSkinCharData.h` → [RanSource/Lib_Engine/Meshs/DxSkinCharData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinCharData.h)

- `ClInclude` `Meshs\DxSkinDataDummy.h` → [RanSource/Lib_Engine/Meshs/DxSkinDataDummy.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinDataDummy.h)

- `ClInclude` `Meshs\DxSkinDefine.h` → [RanSource/Lib_Engine/Meshs/DxSkinDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinDefine.h)

- `ClInclude` `Meshs\DxSkinEffResult.h` → [RanSource/Lib_Engine/Meshs/DxSkinEffResult.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinEffResult.h)

- `ClInclude` `Meshs\DxSkinMesh9.h` → [RanSource/Lib_Engine/Meshs/DxSkinMesh9.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.h)

- `ClInclude` `Meshs\DxSkinMesh9_NORMAL.h` → [RanSource/Lib_Engine/Meshs/DxSkinMesh9_NORMAL.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9_NORMAL.h)

- `ClInclude` `Meshs\DxSkinMeshContainer9.h` → [RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h)

- `ClInclude` `Meshs\DxSkinMeshMan.h` → [RanSource/Lib_Engine/Meshs/DxSkinMeshMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshMan.h)

- `ClInclude` `Meshs\DxSkinObject.h` → [RanSource/Lib_Engine/Meshs/DxSkinObject.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinObject.h)

- `ClInclude` `Meshs\DxSkinPieceContainer.h` → [RanSource/Lib_Engine/Meshs/DxSkinPieceContainer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinPieceContainer.h)

- `ClInclude` `Meshs\DxSkinVB_ATT.h` → [RanSource/Lib_Engine/Meshs/DxSkinVB_ATT.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinVB_ATT.h)

- `ClInclude` `Meshs\DxSMeshDATA.h` → [RanSource/Lib_Engine/Meshs/DxSMeshDATA.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.h)

- `ClInclude` `Meshs\NsSMeshSceneGraph.h` → [RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.h)

- `ClInclude` `Meshs\SAnimation.h` → [RanSource/Lib_Engine/Meshs/SAnimation.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.h)

- `ClInclude` `DxSound\BgmSound.h` → [RanSource/Lib_Engine/DxSound/BgmSound.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.h)

- `ClInclude` `DxSound\BgmSoundData.h` → [RanSource/Lib_Engine/DxSound/BgmSoundData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSoundData.h)

- `ClInclude` `DxSound\CharacterSound.h` → [RanSource/Lib_Engine/DxSound/CharacterSound.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/CharacterSound.h)

- `ClInclude` `DxSound\DxSoundLib.h` → [RanSource/Lib_Engine/DxSound/DxSoundLib.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/DxSoundLib.h)

- `ClInclude` `DxSound\DxSoundMan.h` → [RanSource/Lib_Engine/DxSound/DxSoundMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/DxSoundMan.h)

- `ClInclude` `DxSound\MovableSound.h` → [RanSource/Lib_Engine/DxSound/MovableSound.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.h)

- `ClInclude` `DxSound\StaticSoundMan.h` → [RanSource/Lib_Engine/DxSound/StaticSoundMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.h)

- `ClInclude` `DxSound\SuperSound.h` → [RanSource/Lib_Engine/DxSound/SuperSound.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/SuperSound.h)

- `ClInclude` `DxResponseMan.h` → [RanSource/Lib_Engine/DxResponseMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxResponseMan.h)

- `ClInclude` `DxCommon\Collision.h` → [RanSource/Lib_Engine/DxCommon/Collision.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/Collision.h)

- `ClInclude` `DxCommon\d3dfont.h` → [RanSource/Lib_Engine/DxCommon/d3dfont.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/d3dfont.h)

- `ClInclude` `DxCommon\D3DFontX.h` → [RanSource/Lib_Engine/DxCommon/D3DFontX.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.h)

- `ClInclude` `DxCommon\DebugSet.h` → [RanSource/Lib_Engine/DxCommon/DebugSet.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.h)

- `ClInclude` `DxCommon\DxBackUpRendTarget.h` → [RanSource/Lib_Engine/DxCommon/DxBackUpRendTarget.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxBackUpRendTarget.h)

- `ClInclude` `DxCommon\DxCamAniMan.h` → [RanSource/Lib_Engine/DxCommon/DxCamAniMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxCamAniMan.h)

- `ClInclude` `DxCommon\DxClubMan.h` → [RanSource/Lib_Engine/DxCommon/DxClubMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxClubMan.h)

- `ClInclude` `DxCommon\DxCubeMap.h` → [RanSource/Lib_Engine/DxCommon/DxCubeMap.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxCubeMap.h)

- `ClInclude` `DxCommon\DxCursor.h` → [RanSource/Lib_Engine/DxCommon/DxCursor.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxCursor.h)

- `ClInclude` `DxCommon\DxCustomTypes.h` → [RanSource/Lib_Engine/DxCommon/DxCustomTypes.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxCustomTypes.h)

- `ClInclude` `DxCommon\DxDamper.h` → [RanSource/Lib_Engine/DxCommon/DxDamper.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxDamper.h)

- `ClInclude` `DxCommon\DxDynamicVB.h` → [RanSource/Lib_Engine/DxCommon/DxDynamicVB.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxDynamicVB.h)

- `ClInclude` `DxCommon\DxEditBox.h` → [RanSource/Lib_Engine/DxCommon/DxEditBox.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEditBox.h)

- `ClInclude` `DxCommon\DxEditMat.h` → [RanSource/Lib_Engine/DxCommon/DxEditMat.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEditMat.h)

- `ClInclude` `DxCommon\DxEffToTexMan.h` → [RanSource/Lib_Engine/DxCommon/DxEffToTexMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEffToTexMan.h)

- `ClInclude` `DxCommon\DxEnvironment.h` → [RanSource/Lib_Engine/DxCommon/DxEnvironment.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.h)

- `ClInclude` `DxCommon\DxFogMan.h` → [RanSource/Lib_Engine/DxCommon/DxFogMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxFogMan.h)

- `ClInclude` `DxCommon\DxFontMan.h` → [RanSource/Lib_Engine/DxCommon/DxFontMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxFontMan.h)

- `ClInclude` `DxCommon\DxGlowMan.h` → [RanSource/Lib_Engine/DxCommon/DxGlowMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.h)

- `ClInclude` `DxCommon\DxGrapUtils.h` → [RanSource/Lib_Engine/DxCommon/DxGrapUtils.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGrapUtils.h)

- `ClInclude` `DxCommon\DxInputDevice.h` → [RanSource/Lib_Engine/DxCommon/DxInputDevice.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.h)

- `ClInclude` `DxCommon\DxLightMan.h` → [RanSource/Lib_Engine/DxCommon/DxLightMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxLightMan.h)

- `ClInclude` `DxCommon\DxMeshTexMan.h` → [RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.h)

- `ClInclude` `DxCommon\DxMethods.h` → [RanSource/Lib_Engine/DxCommon/DxMethods.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h)

- `ClInclude` `DxCommon\DxObject.h` → [RanSource/Lib_Engine/DxCommon/DxObject.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObject.h)

- `ClInclude` `DxCommon\DxObjectMRS.h` → [RanSource/Lib_Engine/DxCommon/DxObjectMRS.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h)

- `ClInclude` `DxCommon\DxPhysical.h` → [RanSource/Lib_Engine/DxCommon/DxPhysical.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.h)

- `ClInclude` `DxCommon\DxPostProcess.h` → [RanSource/Lib_Engine/DxCommon/DxPostProcess.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPostProcess.h)

- `ClInclude` `DxCommon\DxQUADTree.h` → [RanSource/Lib_Engine/DxCommon/DxQUADTree.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.h)

- `ClInclude` `DxCommon\DxRenderStates.h` → [RanSource/Lib_Engine/DxCommon/DxRenderStates.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.h)

- `ClInclude` `DxCommon\DxSequenceUV.h` → [RanSource/Lib_Engine/DxCommon/DxSequenceUV.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSequenceUV.h)

- `ClInclude` `DxCommon\DxShadowMap.h` → [RanSource/Lib_Engine/DxCommon/DxShadowMap.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxShadowMap.h)

- `ClInclude` `DxCommon\DxSkyBase.h` → [RanSource/Lib_Engine/DxCommon/DxSkyBase.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.h)

- `ClInclude` `DxCommon\DxSkyCloud.h` → [RanSource/Lib_Engine/DxCommon/DxSkyCloud.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyCloud.h)

- `ClInclude` `DxCommon\DxSkyMan.h` → [RanSource/Lib_Engine/DxCommon/DxSkyMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyMan.h)

- `ClInclude` `DxCommon\DxSpring.h` → [RanSource/Lib_Engine/DxCommon/DxSpring.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSpring.h)

- `ClInclude` `DxCommon\DxSurfaceTex.h` → [RanSource/Lib_Engine/DxCommon/DxSurfaceTex.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSurfaceTex.h)

- `ClInclude` `DxCommon\DxVertexFVF.h` → [RanSource/Lib_Engine/DxCommon/DxVertexFVF.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxVertexFVF.h)

- `ClInclude` `DxCommon\DxViewPort.h` → [RanSource/Lib_Engine/DxCommon/DxViewPort.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxViewPort.h)

- `ClInclude` `DxCommon\DxWeatherMan.h` → [RanSource/Lib_Engine/DxCommon/DxWeatherMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.h)

- `ClInclude` `DxCommon\DxWind.h` → [RanSource/Lib_Engine/DxCommon/DxWind.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWind.h)

- `ClInclude` `DxCommon\EditMeshs.h` → [RanSource/Lib_Engine/DxCommon/EditMeshs.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/EditMeshs.h)

- `ClInclude` `DxCommon\GammaControl.h` → [RanSource/Lib_Engine/DxCommon/GammaControl.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/GammaControl.h)

- `ClInclude` `DxCommon\MatrixDecompose.h` → [RanSource/Lib_Engine/DxCommon/MatrixDecompose.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/MatrixDecompose.h)

- `ClInclude` `DxCommon\MemoryTexture.h` → [RanSource/Lib_Engine/DxCommon/MemoryTexture.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/MemoryTexture.h)

- `ClInclude` `DxCommon\NsCollisionMap.h` → [RanSource/Lib_Engine/DxCommon/NsCollisionMap.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.h)

- `ClInclude` `DxCommon\NsOCTree.h` → [RanSource/Lib_Engine/DxCommon/NsOCTree.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTree.h)

- `ClInclude` `DxCommon\NsOptimizeMesh.h` → [RanSource/Lib_Engine/DxCommon/NsOptimizeMesh.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOptimizeMesh.h)

- `ClInclude` `DxCommon\ScanCode.h` → [RanSource/Lib_Engine/DxCommon/ScanCode.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/ScanCode.h)

- `ClInclude` `DxCommon\TextureManager.h` → [RanSource/Lib_Engine/DxCommon/TextureManager.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/TextureManager.h)

- `ClInclude` `G-Logic\DxConsoleMsg.h` → [RanSource/Lib_Engine/G-Logic/DxConsoleMsg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/DxConsoleMsg.h)

- `ClInclude` `G-Logic\DxMsgProcessor.h` → [RanSource/Lib_Engine/G-Logic/DxMsgProcessor.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/DxMsgProcessor.h)

- `ClInclude` `G-Logic\DxMsgServer.h` → [RanSource/Lib_Engine/G-Logic/DxMsgServer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/DxMsgServer.h)

- `ClInclude` `G-Logic\GLActiveMap.h` → [RanSource/Lib_Engine/G-Logic/GLActiveMap.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLActiveMap.h)

- `ClInclude` `G-Logic\GLCrowTracer.h` → [RanSource/Lib_Engine/G-Logic/GLCrowTracer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLCrowTracer.h)

- `ClInclude` `G-Logic\GLDBMan.h` → [RanSource/Lib_Engine/G-Logic/GLDBMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDBMan.h)

- `ClInclude` `G-Logic\GLDefine.h` → [RanSource/Lib_Engine/G-Logic/GLDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDefine.h)

- `ClInclude` `G-Logic\GLList.h` → [RanSource/Lib_Engine/G-Logic/GLList.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLList.h)

- `ClInclude` `G-Logic\GLogic.h` → [RanSource/Lib_Engine/G-Logic/GLogic.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLogic.h)

- `ClInclude` `G-Logic\GLPeriod.h` → [RanSource/Lib_Engine/G-Logic/GLPeriod.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLPeriod.h)

- `ClInclude` `G-Logic\GLQuadTree.h` → [RanSource/Lib_Engine/G-Logic/GLQuadTree.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h)

- `ClInclude` `Hash\CHash.h` → [RanSource/Lib_Engine/Hash/CHash.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Hash/CHash.h)

- `ClInclude` `Hash\CRC32.h` → [RanSource/Lib_Engine/Hash/CRC32.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Hash/CRC32.h)

- `ClInclude` `Hash\gosthash.h` → [RanSource/Lib_Engine/Hash/gosthash.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Hash/gosthash.h)

- `ClInclude` `Hash\HashCommon.h` → [RanSource/Lib_Engine/Hash/HashCommon.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Hash/HashCommon.h)

- `ClInclude` `Hash\md2.h` → [RanSource/Lib_Engine/Hash/md2.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Hash/md2.h)

- `ClInclude` `Hash\md4.h` → [RanSource/Lib_Engine/Hash/md4.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Hash/md4.h)

- `ClInclude` `Hash\md5.h` → [RanSource/Lib_Engine/Hash/md5.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Hash/md5.h)

- `ClInclude` `Hash\sha1.h` → [RanSource/Lib_Engine/Hash/sha1.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Hash/sha1.h)

- `ClInclude` `Hash\sha2.h` → [RanSource/Lib_Engine/Hash/sha2.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Hash/sha2.h)

- `ClInclude` `NaviMesh\actor.h` → [RanSource/Lib_Engine/NaviMesh/actor.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/actor.h)

- `ClInclude` `NaviMesh\line2d.h` → [RanSource/Lib_Engine/NaviMesh/line2d.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h)

- `ClInclude` `NaviMesh\navigationcell.h` → [RanSource/Lib_Engine/NaviMesh/navigationcell.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h)

- `ClInclude` `NaviMesh\navigationheap.h` → [RanSource/Lib_Engine/NaviMesh/navigationheap.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationheap.h)

- `ClInclude` `NaviMesh\navigationmesh.h` → [RanSource/Lib_Engine/NaviMesh/navigationmesh.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h)

- `ClInclude` `NaviMesh\navigationpath.h` → [RanSource/Lib_Engine/NaviMesh/navigationpath.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h)

- `ClInclude` `NaviMesh\Navigations.h` → [RanSource/Lib_Engine/NaviMesh/Navigations.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/Navigations.h)

- `ClInclude` `NaviMesh\plane.h` → [RanSource/Lib_Engine/NaviMesh/plane.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h)

- `ClInclude` `TextTexture\TextColor.h` → [RanSource/Lib_Engine/TextTexture/TextColor.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.h)

- `ClInclude` `TextTexture\TextGroup.h` → [RanSource/Lib_Engine/TextTexture/TextGroup.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextGroup.h)

- `ClInclude` `TextTexture\TextNode.h` → [RanSource/Lib_Engine/TextTexture/TextNode.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextNode.h)

- `ClInclude` `TextTexture\TextObject.h` → [RanSource/Lib_Engine/TextTexture/TextObject.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextObject.h)

- `ClInclude` `TextTexture\TextTexture.h` → [RanSource/Lib_Engine/TextTexture/TextTexture.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.h)

- `ClInclude` `TextTexture\TextTexture16.h` → [RanSource/Lib_Engine/TextTexture/TextTexture16.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture16.h)

- `ClInclude` `TextTexture\TextTexture32.h` → [RanSource/Lib_Engine/TextTexture/TextTexture32.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture32.h)

- `ClInclude` `TextTexture\TextUtil.h` → [RanSource/Lib_Engine/TextTexture/TextUtil.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextUtil.h)

- `ClInclude` `Utils\BlockProg.h` → [RanSource/Lib_Engine/Utils/BlockProg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.h)

- `ClInclude` `Utils\CrashFileNames.h` → [RanSource/Lib_Engine/Utils/CrashFileNames.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/CrashFileNames.h)

- `ClInclude` `Utils\DaumGameParameter.h` → [RanSource/Lib_Engine/Utils/DaumGameParameter.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/DaumGameParameter.h)

- `ClInclude` `Utils\ExceptionHandler.h` → [RanSource/Lib_Engine/Utils/ExceptionHandler.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/ExceptionHandler.h)

- `ClInclude` `Utils\FunctionStackTrace.h` → [RanSource/Lib_Engine/Utils/FunctionStackTrace.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/FunctionStackTrace.h)

- `ClInclude` `Utils\GetWinVer.h` → [RanSource/Lib_Engine/Utils/GetWinVer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/GetWinVer.h)

- `ClInclude` `Utils\HPro.h` → [RanSource/Lib_Engine/Utils/HPro.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/HPro.h)

- `ClInclude` `Utils\MinBugTrap.h` → [RanSource/Lib_Engine/Utils/MinBugTrap.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/MinBugTrap.h)

- `ClInclude` `Utils\MiniVersion.h` → [RanSource/Lib_Engine/Utils/MiniVersion.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/MiniVersion.h)

- `ClInclude` `Utils\RanFilter.h` → [RanSource/Lib_Engine/Utils/RanFilter.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/RanFilter.h)

- `ClInclude` `Utils\RANPARAM.h` → [RanSource/Lib_Engine/Utils/RANPARAM.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/RANPARAM.h)

- `ClInclude` `Utils\RegFunction.h` → [RanSource/Lib_Engine/Utils/RegFunction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/RegFunction.h)

- `ClInclude` `Utils\SimpleProcessAPI.h` → [RanSource/Lib_Engine/Utils/SimpleProcessAPI.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/SimpleProcessAPI.h)

- `ClInclude` `Utils\Slangfilter.h` → [RanSource/Lib_Engine/Utils/Slangfilter.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.h)

- `ClInclude` `Utils\SoundSourceMan.h` → [RanSource/Lib_Engine/Utils/SoundSourceMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/SoundSourceMan.h)

- `ClInclude` `Utils\webbrowser2.h` → [RanSource/Lib_Engine/Utils/webbrowser2.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.h)

- `ClCompile` `Common\ByteCrypt.cpp` → [RanSource/Lib_Engine/Common/ByteCrypt.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/ByteCrypt.cpp)

- `ClCompile` `Common\lua_tinker.cpp` → [RanSource/Lib_Engine/Common/lua_tinker.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp)

- `ClCompile` `Common\XMLEncrypt.cpp` → [RanSource/Lib_Engine/Common/XMLEncrypt.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/XMLEncrypt.cpp)

- `ClCompile` `Crypt.cpp` → [RanSource/Lib_Engine/Crypt.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Crypt.cpp)

- `ClCompile` `DxCommon\bmp2jpeg.cpp` → [RanSource/Lib_Engine/DxCommon/bmp2jpeg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/bmp2jpeg.cpp)

- `ClCompile` `DxCommon\MemoryXFile.cpp` → [RanSource/Lib_Engine/DxCommon/MemoryXFile.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/MemoryXFile.cpp)

- `ClCompile` `DxCommon\NsOCTreeSaveLoad2.cpp` → [RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad2.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad2.cpp)

- `ClCompile` `DxEffect\Char\DxEffCharAroundEff.cpp` → [RanSource/Lib_Engine/DxEffect/Char/DxEffCharAroundEff.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharAroundEff.cpp)

- `ClCompile` `DxEffect\Char\DxEffCharData2.cpp` → [RanSource/Lib_Engine/DxEffect/Char/DxEffCharData2.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData2.cpp)

- `ClCompile` `DxEffect\Char\DxEffSelfEffect.cpp` → [RanSource/Lib_Engine/DxEffect/Char/DxEffSelfEffect.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffSelfEffect.cpp)

- `ClCompile` `DxEffect\DxPiece2.cpp` → [RanSource/Lib_Engine/DxEffect/DxPiece2.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece2.cpp)

- `ClCompile` `DxEffect\DxTexEffVisualMaterial.cpp` → [RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial.cpp)

- `ClCompile` `DxEffect\DxTexEffVisualMaterial2.cpp` → [RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial2.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffVisualMaterial2.cpp)

- `ClCompile` `DxEffect\Single\DxEffExtra.cpp` → [RanSource/Lib_Engine/DxEffect/Single/DxEffExtra.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffExtra.cpp)

- `ClCompile` `DxEffect\Single\DxEffSinglePropGManSaveLoad.cpp` → [RanSource/Lib_Engine/DxEffect/Single/DxEffSinglePropGManSaveLoad.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffSinglePropGManSaveLoad.cpp)

- `ClCompile` `GUInterface\BasicButtonRadio.cpp` → [RanSource/Lib_Engine/GUInterface/BasicButtonRadio.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/BasicButtonRadio.cpp)

- `ClCompile` `GUInterface\BasicButtonText.cpp` → [RanSource/Lib_Engine/GUInterface/BasicButtonText.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/BasicButtonText.cpp)

- `ClCompile` `GUInterface\Cursor.cpp` → [RanSource/Lib_Engine/GUInterface/Cursor.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/Cursor.cpp)

- `ClCompile` `GUInterface\GameTextLoader.cpp` → [RanSource/Lib_Engine/GUInterface/GameTextLoader.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/GameTextLoader.cpp)

- `ClCompile` `GUInterface\InterfaceCfg.cpp` → [RanSource/Lib_Engine/GUInterface/InterfaceCfg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfg.cpp)

- `ClCompile` `GUInterface\InterfaceCfgXml.cpp` → [RanSource/Lib_Engine/GUInterface/InterfaceCfgXml.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/InterfaceCfgXml.cpp)

- `ClCompile` `GUInterface\ListXML.cpp` → [RanSource/Lib_Engine/GUInterface/ListXML.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/ListXML.cpp)

- `ClCompile` `GUInterface\PositionKeeper.cpp` → [RanSource/Lib_Engine/GUInterface/PositionKeeper.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/PositionKeeper.cpp)

- `ClCompile` `GUInterface\RanXML.cpp` → [RanSource/Lib_Engine/GUInterface/RanXML.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/RanXML.cpp)

- `ClCompile` `GUInterface\RanXMLParser.cpp` → [RanSource/Lib_Engine/GUInterface/RanXMLParser.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/RanXMLParser.cpp)

- `ClCompile` `GUInterface\tinyxml.cpp` → [RanSource/Lib_Engine/GUInterface/tinyxml.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxml.cpp)

- `ClCompile` `GUInterface\tinyxmlerror.cpp` → [RanSource/Lib_Engine/GUInterface/tinyxmlerror.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxmlerror.cpp)

- `ClCompile` `GUInterface\tinyxmlparser.cpp` → [RanSource/Lib_Engine/GUInterface/tinyxmlparser.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/tinyxmlparser.cpp)

- `ClCompile` `GUInterface\UIControl.cpp` → [RanSource/Lib_Engine/GUInterface/UIControl.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControl.cpp)

- `ClCompile` `GUInterface\UIControlContainer.cpp` → [RanSource/Lib_Engine/GUInterface/UIControlContainer.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlContainer.cpp)

- `ClCompile` `GUInterface\UIControlDefine.cpp` → [RanSource/Lib_Engine/GUInterface/UIControlDefine.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlDefine.cpp)

- `ClCompile` `GUInterface\UIControlEx.cpp` → [RanSource/Lib_Engine/GUInterface/UIControlEx.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlEx.cpp)

- `ClCompile` `GUInterface\UIControlMessage.cpp` → [RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlMessage.cpp)

- `ClCompile` `GUInterface\UIControlUpdate.cpp` → [RanSource/Lib_Engine/GUInterface/UIControlUpdate.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIControlUpdate.cpp)

- `ClCompile` `GUInterface\UIDebugSet.cpp` → [RanSource/Lib_Engine/GUInterface/UIDebugSet.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDebugSet.cpp)

- `ClCompile` `GUInterface\UIFocusContainer.cpp` → [RanSource/Lib_Engine/GUInterface/UIFocusContainer.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIFocusContainer.cpp)

- `ClCompile` `GUInterface\UIGroup.cpp` → [RanSource/Lib_Engine/GUInterface/UIGroup.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIGroup.cpp)

- `ClCompile` `GUInterface\UIGroupBasic.cpp` → [RanSource/Lib_Engine/GUInterface/UIGroupBasic.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIGroupBasic.cpp)

- `ClCompile` `GUInterface\UIGroupParentFunc.cpp` → [RanSource/Lib_Engine/GUInterface/UIGroupParentFunc.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIGroupParentFunc.cpp)

- `ClCompile` `GUInterface\UIKeyCheck.cpp` → [RanSource/Lib_Engine/GUInterface/UIKeyCheck.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIKeyCheck.cpp)

- `ClCompile` `GUInterface\UIMan.cpp` → [RanSource/Lib_Engine/GUInterface/UIMan.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIMan.cpp)

- `ClCompile` `GUInterface\UIManBasic.cpp` → [RanSource/Lib_Engine/GUInterface/UIManBasic.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIManBasic.cpp)

- `ClCompile` `GUInterface\UIMessageQueue.cpp` → [RanSource/Lib_Engine/GUInterface/UIMessageQueue.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIMessageQueue.cpp)

- `ClCompile` `GUInterface\UIRenderQueue.cpp` → [RanSource/Lib_Engine/GUInterface/UIRenderQueue.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIRenderQueue.cpp)

- `ClCompile` `GUInterface\UITextUtil.cpp` → [RanSource/Lib_Engine/GUInterface/UITextUtil.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UITextUtil.cpp)

- `ClCompile` `Hash\MD52.cpp` → [RanSource/Lib_Engine/Hash/MD52.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Hash/MD52.cpp)

- `ClCompile` `Meshs\DxAttBone.cpp` → [RanSource/Lib_Engine/Meshs/DxAttBone.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBone.cpp)

- `ClCompile` `Meshs\DxAttBoneData.cpp` → [RanSource/Lib_Engine/Meshs/DxAttBoneData.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneData.cpp)

- `ClCompile` `Meshs\DxAttBoneDataSaveLoad.cpp` → [RanSource/Lib_Engine/Meshs/DxAttBoneDataSaveLoad.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneDataSaveLoad.cpp)

- `ClCompile` `Meshs\DxAttBoneLink.cpp` → [RanSource/Lib_Engine/Meshs/DxAttBoneLink.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneLink.cpp)

- `ClCompile` `Meshs\DxAttBoneLinkSaveLoad.cpp` → [RanSource/Lib_Engine/Meshs/DxAttBoneLinkSaveLoad.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneLinkSaveLoad.cpp)

- `ClCompile` `Meshs\DxAttBoneRender.cpp` → [RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.cpp)

- `ClCompile` `Meshs\DxBoneCollector.cpp` → [RanSource/Lib_Engine/Meshs/DxBoneCollector.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxBoneCollector.cpp)

- `ClCompile` `Meshs\DxPieceDefine.cpp` → [RanSource/Lib_Engine/Meshs/DxPieceDefine.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxPieceDefine.cpp)

- `ClCompile` `Meshs\DxSkinCharDataSaveLoad.cpp` → [RanSource/Lib_Engine/Meshs/DxSkinCharDataSaveLoad.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinCharDataSaveLoad.cpp)

- `ClCompile` `Meshs\DxSkinPieceMaterial.cpp` → [RanSource/Lib_Engine/Meshs/DxSkinPieceMaterial.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinPieceMaterial.cpp)

- `ClCompile` `Meshs\DxSkinPieceSaveLoad.cpp` → [RanSource/Lib_Engine/Meshs/DxSkinPieceSaveLoad.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinPieceSaveLoad.cpp)

- `ClCompile` `Meshs\DxSTrace.cpp` → [RanSource/Lib_Engine/Meshs/DxSTrace.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSTrace.cpp)

- `ClCompile` `Meshs\DxUserSlot.cpp` → [RanSource/Lib_Engine/Meshs/DxUserSlot.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxUserSlot.cpp)

- `ClCompile` `Meshs\DxVehicle.cpp` → [RanSource/Lib_Engine/Meshs/DxVehicle.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxVehicle.cpp)

- `ClCompile` `Meshs\DxVehicleData.cpp` → [RanSource/Lib_Engine/Meshs/DxVehicleData.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxVehicleData.cpp)

- `ClCompile` `Meshs\DxVehicleDataSaveLoad.cpp` → [RanSource/Lib_Engine/Meshs/DxVehicleDataSaveLoad.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxVehicleDataSaveLoad.cpp)

- `ClCompile` `Meshs\SAnimationInfo.cpp` → [RanSource/Lib_Engine/Meshs/SAnimationInfo.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfo.cpp)

- `ClCompile` `Meshs\SAnimationInfoSaveLoad.cpp` → [RanSource/Lib_Engine/Meshs/SAnimationInfoSaveLoad.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationInfoSaveLoad.cpp)

- `ClCompile` `Meshs\SAnimationSaveLoad.cpp` → [RanSource/Lib_Engine/Meshs/SAnimationSaveLoad.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimationSaveLoad.cpp)

- `ClCompile` `NaviMesh\playpen.cpp` → [RanSource/Lib_Engine/NaviMesh/playpen.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/playpen.cpp)

- `ClCompile` `stdafx.cpp` → [RanSource/Lib_Engine/stdafx.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.cpp)

- `ClCompile` `Common\BaseString.cpp` → [RanSource/Lib_Engine/Common/BaseString.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/BaseString.cpp)

- `ClCompile` `Common\BugTrapStr.cpp` → [RanSource/Lib_Engine/Common/BugTrapStr.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/BugTrapStr.cpp)

- `ClCompile` `Common\ByteStream.cpp` → [RanSource/Lib_Engine/Common/ByteStream.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/ByteStream.cpp)

- `ClCompile` `Common\CFileFind.cpp` → [RanSource/Lib_Engine/Common/CFileFind.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/CFileFind.cpp)

- `ClCompile` `Common\charset.cpp` → [RanSource/Lib_Engine/Common/charset.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/charset.cpp)

- `ClCompile` `Common\CommonWeb.cpp` → [RanSource/Lib_Engine/Common/CommonWeb.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/CommonWeb.cpp)

- `ClCompile` `Common\CompByte.cpp` → [RanSource/Lib_Engine/Common/CompByte.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/CompByte.cpp)

- `ClCompile` `Common\creportfiles.cpp` → [RanSource/Lib_Engine/Common/creportfiles.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/creportfiles.cpp)

- `ClCompile` `Common\DoubleBuffering.cpp` → [RanSource/Lib_Engine/Common/DoubleBuffering.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DoubleBuffering.cpp)

- `ClCompile` `Common\DXInputString.cpp` → [RanSource/Lib_Engine/Common/DXInputString.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/DXInputString.cpp)

- `ClCompile` `Common\gassert.cpp` → [RanSource/Lib_Engine/Common/gassert.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/gassert.cpp)

- `ClCompile` `Common\gltexfile.cpp` → [RanSource/Lib_Engine/Common/gltexfile.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/gltexfile.cpp)

- `ClCompile` `Common\IMEEdit.cpp` → [RanSource/Lib_Engine/Common/IMEEdit.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IMEEdit.cpp)

- `ClCompile` `Common\IniLoader.cpp` → [RanSource/Lib_Engine/Common/IniLoader.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/IniLoader.cpp)

- `ClCompile` `Common\Method.cpp` → [RanSource/Lib_Engine/Common/Method.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Method.cpp)

- `ClCompile` `Common\profile.cpp` → [RanSource/Lib_Engine/Common/profile.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.cpp)

- `ClCompile` `Common\Rijndael.cpp` → [RanSource/Lib_Engine/Common/Rijndael.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Rijndael.cpp)

- `ClCompile` `Common\seqrandom.cpp` → [RanSource/Lib_Engine/Common/seqrandom.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/seqrandom.cpp)

- `ClCompile` `Common\SerialFile.cpp` → [RanSource/Lib_Engine/Common/SerialFile.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SerialFile.cpp)

- `ClCompile` `Common\SerialMemory.cpp` → [RanSource/Lib_Engine/Common/SerialMemory.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SerialMemory.cpp)

- `ClCompile` `Common\SFileSystem.cpp` → [RanSource/Lib_Engine/Common/SFileSystem.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SFileSystem.cpp)

- `ClCompile` `Common\SHA.CPP` → [RanSource/Lib_Engine/Common/SHA.CPP](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SHA.CPP)

- `ClCompile` `Common\StringFile.cpp` → [RanSource/Lib_Engine/Common/StringFile.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringFile.cpp)

- `ClCompile` `Common\StringMemory.cpp` → [RanSource/Lib_Engine/Common/StringMemory.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringMemory.cpp)

- `ClCompile` `Common\StringUtils.cpp` → [RanSource/Lib_Engine/Common/StringUtils.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/StringUtils.cpp)

- `ClCompile` `Common\SUBPATH.cpp` → [RanSource/Lib_Engine/Common/SUBPATH.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SUBPATH.cpp)

- `ClCompile` `Common\Unzipper.cpp` → [RanSource/Lib_Engine/Common/Unzipper.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/Unzipper.cpp)

- `ClCompile` `DxCommon9\dxstdafx.cpp` → [RanSource/Lib_Engine/DxCommon9/dxstdafx.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/dxstdafx.cpp)

- `ClCompile` `DxCommon9\DXUT.cpp` → [RanSource/Lib_Engine/DxCommon9/DXUT.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUT.cpp)

- `ClCompile` `DxCommon9\DXUTenum.cpp` → [RanSource/Lib_Engine/DxCommon9/DXUTenum.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTenum.cpp)

- `ClCompile` `DxCommon9\DXUTgui.cpp` → [RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.cpp)

- `ClCompile` `DxCommon9\DXUTMesh.cpp` → [RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTMesh.cpp)

- `ClCompile` `DxCommon9\DXUTmisc.cpp` → [RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTmisc.cpp)

- `ClCompile` `DxCommon9\getdxver.cpp` → [RanSource/Lib_Engine/DxCommon9/getdxver.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/getdxver.cpp)

- `ClCompile` `DxFrame\d3dapp.cpp` → [RanSource/Lib_Engine/DxFrame/d3dapp.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/d3dapp.cpp)

- `ClCompile` `DxFrame\dsutil.cpp` → [RanSource/Lib_Engine/DxFrame/dsutil.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp)

- `ClCompile` `DxFrame\dxutil.cpp` → [RanSource/Lib_Engine/DxFrame/dxutil.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dxutil.cpp)

- `ClCompile` `DxFrame\xrmxftmpl.cpp` → [RanSource/Lib_Engine/DxFrame/xrmxftmpl.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/xrmxftmpl.cpp)

- `ClCompile` `DxEffect\EffAni\DxEffAni.cpp` → [RanSource/Lib_Engine/DxEffect/EffAni/DxEffAni.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAni.cpp)

- `ClCompile` `DxEffect\EffAni\DxEffAniFaceOff.cpp` → [RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniFaceOff.cpp)

- `ClCompile` `DxEffect\EffAni\DxEffAniGhosting.cpp` → [RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniGhosting.cpp)

- `ClCompile` `DxEffect\EffAni\DxEffAniPlayer.cpp` → [RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniPlayer.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniPlayer.cpp)

- `ClCompile` `DxEffect\EffAni\DxEffAniSingle.cpp` → [RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniSingle.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniSingle.cpp)

- `ClCompile` `DxEffect\EffAni\DxEffAniTrace.cpp` → [RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniTrace.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffAni/DxEffAniTrace.cpp)

- `ClCompile` `DxEffect\Char\DxEffChar.cpp` → [RanSource/Lib_Engine/DxEffect/Char/DxEffChar.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffChar.cpp)

- `ClCompile` `DxEffect\Char\DxEffCharAlpha.cpp` → [RanSource/Lib_Engine/DxEffect/Char/DxEffCharAlpha.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharAlpha.cpp)

- `ClCompile` `DxEffect\Char\DxEffCharAmbient.cpp` → [RanSource/Lib_Engine/DxEffect/Char/DxEffCharAmbient.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharAmbient.cpp)

- `ClCompile` `DxEffect\Char\DxEffCharArrow.cpp` → [RanSource/Lib_Engine/DxEffect/Char/DxEffCharArrow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharArrow.cpp)

- `ClCompile` `DxEffect\Char\DxEffCharAttribute.cpp` → [RanSource/Lib_Engine/DxEffect/Char/DxEffCharAttribute.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharAttribute.cpp)

- `ClCompile` `DxEffect\Char\DxEffCharBlur.cpp` → [RanSource/Lib_Engine/DxEffect/Char/DxEffCharBlur.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBlur.cpp)

- `ClCompile` `DxEffect\Char\DxEffCharBoneListEff.cpp` → [RanSource/Lib_Engine/DxEffect/Char/DxEffCharBoneListEff.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBoneListEff.cpp)

- `ClCompile` `DxEffect\Char\DxEffCharBonePosEff.cpp` → [RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharBonePosEff.cpp)

- `ClCompile` `DxEffect\Char\DxEffCharCloneBlur.cpp` → [RanSource/Lib_Engine/DxEffect/Char/DxEffCharCloneBlur.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharCloneBlur.cpp)

- `ClCompile` `DxEffect\Char\DxEffCharData.cpp` → [RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.cpp)

- `ClCompile` `DxEffect\Char\DxEffCharDot3.cpp` → [RanSource/Lib_Engine/DxEffect/Char/DxEffCharDot3.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharDot3.cpp)

- `ClCompile` `DxEffect\Char\DxEffCharDust.cpp` → [RanSource/Lib_Engine/DxEffect/Char/DxEffCharDust.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharDust.cpp)

- `ClCompile` `DxEffect\Char\DxEffCharEmit.cpp` → [RanSource/Lib_Engine/DxEffect/Char/DxEffCharEmit.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharEmit.cpp)

- `ClCompile` `DxEffect\Char\DxEffCharGhosting.cpp` → [RanSource/Lib_Engine/DxEffect/Char/DxEffCharGhosting.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharGhosting.cpp)

- `ClCompile` `DxEffect\Char\DxEffCharLevel.cpp` → [RanSource/Lib_Engine/DxEffect/Char/DxEffCharLevel.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLevel.cpp)

- `ClCompile` `DxEffect\Char\DxEffCharLine2BoneEff.cpp` → [RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharLine2BoneEff.cpp)

- `ClCompile` `DxEffect\Char\DxEffCharMark.cpp` → [RanSource/Lib_Engine/DxEffect/Char/DxEffCharMark.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharMark.cpp)

- `ClCompile` `DxEffect\Char\DxEffCharMultiTex.cpp` → [RanSource/Lib_Engine/DxEffect/Char/DxEffCharMultiTex.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharMultiTex.cpp)

- `ClCompile` `DxEffect\Char\DxEffCharNeon.cpp` → [RanSource/Lib_Engine/DxEffect/Char/DxEffCharNeon.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharNeon.cpp)

- `ClCompile` `DxEffect\Char\DxEffCharNoAlpha.cpp` → [RanSource/Lib_Engine/DxEffect/Char/DxEffCharNoAlpha.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharNoAlpha.cpp)

- `ClCompile` `DxEffect\Char\DxEffCharNormal.cpp` → [RanSource/Lib_Engine/DxEffect/Char/DxEffCharNormal.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharNormal.cpp)

- `ClCompile` `DxEffect\Char\DxEffCharParticle.cpp` → [RanSource/Lib_Engine/DxEffect/Char/DxEffCharParticle.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharParticle.cpp)

- `ClCompile` `DxEffect\Char\DxEffCharReflection2.cpp` → [RanSource/Lib_Engine/DxEffect/Char/DxEffCharReflection2.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharReflection2.cpp)

- `ClCompile` `DxEffect\Char\DxEffCharShock.cpp` → [RanSource/Lib_Engine/DxEffect/Char/DxEffCharShock.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharShock.cpp)

- `ClCompile` `DxEffect\Char\DxEffCharSingle.cpp` → [RanSource/Lib_Engine/DxEffect/Char/DxEffCharSingle.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharSingle.cpp)

- `ClCompile` `DxEffect\Char\DxEffCharSpecular.cpp` → [RanSource/Lib_Engine/DxEffect/Char/DxEffCharSpecular.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharSpecular.cpp)

- `ClCompile` `DxEffect\Char\DxEffCharSpecular2.cpp` → [RanSource/Lib_Engine/DxEffect/Char/DxEffCharSpecular2.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharSpecular2.cpp)

- `ClCompile` `DxEffect\Char\DxEffCharTexDiff.cpp` → [RanSource/Lib_Engine/DxEffect/Char/DxEffCharTexDiff.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharTexDiff.cpp)

- `ClCompile` `DxEffect\Char\DxEffCharToon.cpp` → [RanSource/Lib_Engine/DxEffect/Char/DxEffCharToon.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharToon.cpp)

- `ClCompile` `DxEffect\Char\DxEffCharUserColor.cpp` → [RanSource/Lib_Engine/DxEffect/Char/DxEffCharUserColor.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharUserColor.cpp)

- `ClCompile` `DxEffect\Single\DxEffectBlurSys.cpp` → [RanSource/Lib_Engine/DxEffect/Single/DxEffectBlurSys.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectBlurSys.cpp)

- `ClCompile` `DxEffect\Single\DxEffectCamera.cpp` → [RanSource/Lib_Engine/DxEffect/Single/DxEffectCamera.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectCamera.cpp)

- `ClCompile` `DxEffect\DxEffectCloth.cpp` → [RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectCloth.cpp)

- `ClCompile` `DxEffect\Single\DxEffectDecal.cpp` → [RanSource/Lib_Engine/DxEffect/Single/DxEffectDecal.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectDecal.cpp)

- `ClCompile` `DxEffect\DxEffectDot3.cpp` → [RanSource/Lib_Engine/DxEffect/DxEffectDot3.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectDot3.cpp)

- `ClCompile` `DxEffect\DxEffectFrameSaveLoad.cpp` → [RanSource/Lib_Engine/DxEffect/DxEffectFrameSaveLoad.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectFrameSaveLoad.cpp)

- `ClCompile` `DxEffect\DxEffectFrameSetSaveLoad.cpp` → [RanSource/Lib_Engine/DxEffect/DxEffectFrameSetSaveLoad.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectFrameSetSaveLoad.cpp)

- `ClCompile` `DxEffect\DxEffectFur.cpp` → [RanSource/Lib_Engine/DxEffect/DxEffectFur.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectFur.cpp)

- `ClCompile` `DxEffect\DxEffectGlow.cpp` → [RanSource/Lib_Engine/DxEffect/DxEffectGlow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectGlow.cpp)

- `ClCompile` `DxEffect\DxEffectGrass.cpp` → [RanSource/Lib_Engine/DxEffect/DxEffectGrass.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectGrass.cpp)

- `ClCompile` `DxEffect\Single\DxEffectGround.cpp` → [RanSource/Lib_Engine/DxEffect/Single/DxEffectGround.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectGround.cpp)

- `ClCompile` `DxEffect\Single\DxEffectLighting.cpp` → [RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectLighting.cpp)

- `ClCompile` `DxEffect\DxEffectLightMap.cpp` → [RanSource/Lib_Engine/DxEffect/DxEffectLightMap.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectLightMap.cpp)

- `ClCompile` `DxEffect\DxEffectMan.cpp` → [RanSource/Lib_Engine/DxEffect/DxEffectMan.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMan.cpp)

- `ClCompile` `DxEffect\Single\DxEffectMesh.cpp` → [RanSource/Lib_Engine/DxEffect/Single/DxEffectMesh.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectMesh.cpp)

- `ClCompile` `DxEffect\Single\DxEffectMeshPROP.cpp` → [RanSource/Lib_Engine/DxEffect/Single/DxEffectMeshPROP.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectMeshPROP.cpp)

- `ClCompile` `DxEffect\Single\DxEffectMoveRotate.cpp` → [RanSource/Lib_Engine/DxEffect/Single/DxEffectMoveRotate.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectMoveRotate.cpp)

- `ClCompile` `DxEffect\Single\DxEffectMoveTarget.cpp` → [RanSource/Lib_Engine/DxEffect/Single/DxEffectMoveTarget.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectMoveTarget.cpp)

- `ClCompile` `DxEffect\DxEffectMultiTex.cpp` → [RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMultiTex.cpp)

- `ClCompile` `DxEffect\DxEffectNature.cpp` → [RanSource/Lib_Engine/DxEffect/DxEffectNature.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectNature.cpp)

- `ClCompile` `DxEffect\DxEffectNeon.cpp` → [RanSource/Lib_Engine/DxEffect/DxEffectNeon.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectNeon.cpp)

- `ClCompile` `DxEffect\Single\DxEffectParticleSys.cpp` → [RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.cpp)

- `ClCompile` `DxEffect\Single\DxEffectParticleSysDraw.cpp` → [RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSysDraw.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSysDraw.cpp)

- `ClCompile` `DxEffect\Single\DxEffectParticleSysPROP.cpp` → [RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSysPROP.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSysPROP.cpp)

- `ClCompile` `DxEffect\Single\DxEffectParticleSysVer.cpp` → [RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSysVer.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSysVer.cpp)

- `ClCompile` `DxEffect\Single\DxEffectPointLight.cpp` → [RanSource/Lib_Engine/DxEffect/Single/DxEffectPointLight.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectPointLight.cpp)

- `ClCompile` `DxEffect\DxEffectRainDrop.cpp` → [RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDrop.cpp)

- `ClCompile` `DxEffect\DxEffectRainDropEx.cpp` → [RanSource/Lib_Engine/DxEffect/DxEffectRainDropEx.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDropEx.cpp)

- `ClCompile` `DxEffect\DxEffectRainDropFireFly.cpp` → [RanSource/Lib_Engine/DxEffect/DxEffectRainDropFireFly.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRainDropFireFly.cpp)

- `ClCompile` `DxEffect\DxEffectReflect.cpp` → [RanSource/Lib_Engine/DxEffect/DxEffectReflect.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectReflect.cpp)

- `ClCompile` `DxEffect\DxEffectReflectEX.cpp` → [RanSource/Lib_Engine/DxEffect/DxEffectReflectEX.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectReflectEX.cpp)

- `ClCompile` `DxEffect\DxEffectRenderState.cpp` → [RanSource/Lib_Engine/DxEffect/DxEffectRenderState.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRenderState.cpp)

- `ClCompile` `DxEffect\DxEffectRiver.cpp` → [RanSource/Lib_Engine/DxEffect/DxEffectRiver.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiver.cpp)

- `ClCompile` `DxEffect\DxEffectRiverDraw.cpp` → [RanSource/Lib_Engine/DxEffect/DxEffectRiverDraw.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverDraw.cpp)

- `ClCompile` `DxEffect\DxEffectRiverEX.cpp` → [RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverEX.cpp)

- `ClCompile` `DxEffect\DxEffectRiverRainDrop.cpp` → [RanSource/Lib_Engine/DxEffect/DxEffectRiverRainDrop.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectRiverRainDrop.cpp)

- `ClCompile` `DxEffect\Single\DxEffectSequence.cpp` → [RanSource/Lib_Engine/DxEffect/Single/DxEffectSequence.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectSequence.cpp)

- `ClCompile` `DxEffect\DxEffectShadow.cpp` → [RanSource/Lib_Engine/DxEffect/DxEffectShadow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadow.cpp)

- `ClCompile` `DxEffect\DxEffectShadowDraw.cpp` → [RanSource/Lib_Engine/DxEffect/DxEffectShadowDraw.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowDraw.cpp)

- `ClCompile` `DxEffect\DxEffectShadowEX.cpp` → [RanSource/Lib_Engine/DxEffect/DxEffectShadowEX.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowEX.cpp)

- `ClCompile` `DxEffect\DxEffectShadowLow.cpp` → [RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLow.cpp)

- `ClCompile` `DxEffect\DxEffectShadowLowDraw.cpp` → [RanSource/Lib_Engine/DxEffect/DxEffectShadowLowDraw.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowLowDraw.cpp)

- `ClCompile` `DxEffect\DxEffectShadowStatic.cpp` → [RanSource/Lib_Engine/DxEffect/DxEffectShadowStatic.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectShadowStatic.cpp)

- `ClCompile` `DxEffect\Single\DxEffectSkinMesh.cpp` → [RanSource/Lib_Engine/DxEffect/Single/DxEffectSkinMesh.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectSkinMesh.cpp)

- `ClCompile` `DxEffect\DxEffectSpecReflect.cpp` → [RanSource/Lib_Engine/DxEffect/DxEffectSpecReflect.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpecReflect.cpp)

- `ClCompile` `DxEffect\DxEffectSpecular.cpp` → [RanSource/Lib_Engine/DxEffect/DxEffectSpecular.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpecular.cpp)

- `ClCompile` `DxEffect\DxEffectSpecular2.cpp` → [RanSource/Lib_Engine/DxEffect/DxEffectSpecular2.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpecular2.cpp)

- `ClCompile` `DxEffect\DxEffectSpore.cpp` → [RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectSpore.cpp)

- `ClCompile` `DxEffect\DxEffectTiling.cpp` → [RanSource/Lib_Engine/DxEffect/DxEffectTiling.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTiling.cpp)

- `ClCompile` `DxEffect\DxEffectTilingEX.cpp` → [RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingEX.cpp)

- `ClCompile` `DxEffect\DxEffectTilingSaveLoad.cpp` → [RanSource/Lib_Engine/DxEffect/DxEffectTilingSaveLoad.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectTilingSaveLoad.cpp)

- `ClCompile` `DxEffect\DxEffectToon.cpp` → [RanSource/Lib_Engine/DxEffect/DxEffectToon.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectToon.cpp)

- `ClCompile` `DxEffect\DxEffectWater.cpp` → [RanSource/Lib_Engine/DxEffect/DxEffectWater.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater.cpp)

- `ClCompile` `DxEffect\DxEffectWater2.cpp` → [RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWater2.cpp)

- `ClCompile` `DxEffect\DxEffectWaterLight.cpp` → [RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectWaterLight.cpp)

- `ClCompile` `DxEffect\Single\DxEffectWave.cpp` → [RanSource/Lib_Engine/DxEffect/Single/DxEffectWave.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectWave.cpp)

- `ClCompile` `DxEffect\Single\DxEffGroupPlayer.cpp` → [RanSource/Lib_Engine/DxEffect/Single/DxEffGroupPlayer.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffGroupPlayer.cpp)

- `ClCompile` `DxEffect\EffKeep\DxEffKeep.cpp` → [RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.cpp)

- `ClCompile` `DxEffect\EffKeep\DxEffKeepCTColor.cpp` → [RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepCTColor.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepCTColor.cpp)

- `ClCompile` `DxEffect\EffKeep\DxEffKeepCTEdge.cpp` → [RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepCTEdge.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepCTEdge.cpp)

- `ClCompile` `DxEffect\EffKeep\DxEffKeepCTShade.cpp` → [RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepCTShade.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepCTShade.cpp)

- `ClCompile` `DxEffect\EffKeep\DxEffKeepPlayer.cpp` → [RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepPlayer.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeepPlayer.cpp)

- `ClCompile` `DxEffect\Single\DxEffMemPool.cpp` → [RanSource/Lib_Engine/DxEffect/Single/DxEffMemPool.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffMemPool.cpp)

- `ClCompile` `DxEffect\EffProj\DxEffProj.cpp` → [RanSource/Lib_Engine/DxEffect/EffProj/DxEffProj.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffProj/DxEffProj.cpp)

- `ClCompile` `DxEffect\EffProj\DxEffProjGetItem.cpp` → [RanSource/Lib_Engine/DxEffect/EffProj/DxEffProjGetItem.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffProj/DxEffProjGetItem.cpp)

- `ClCompile` `DxEffect\EffProj\DxEffProjSpeed.cpp` → [RanSource/Lib_Engine/DxEffect/EffProj/DxEffProjSpeed.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffProj/DxEffProjSpeed.cpp)

- `ClCompile` `DxEffect\Single\DxEffSingle.cpp` → [RanSource/Lib_Engine/DxEffect/Single/DxEffSingle.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffSingle.cpp)

- `ClCompile` `DxEffect\Single\DxEffSingleMan.cpp` → [RanSource/Lib_Engine/DxEffect/Single/DxEffSingleMan.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffSingleMan.cpp)

- `ClCompile` `DxEffect\Single\DxEffSinglePropGMan.cpp` → [RanSource/Lib_Engine/DxEffect/Single/DxEffSinglePropGMan.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffSinglePropGMan.cpp)

- `ClCompile` `DxEffect\DxFrameAni.cpp` → [RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAni.cpp)

- `ClCompile` `DxEffect\DxFrameAniMan.cpp` → [RanSource/Lib_Engine/DxEffect/DxFrameAniMan.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxFrameAniMan.cpp)

- `ClCompile` `DxEffect\DxLoadShader.cpp` → [RanSource/Lib_Engine/DxEffect/DxLoadShader.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxLoadShader.cpp)

- `ClCompile` `DxEffect\DxMapBlend.cpp` → [RanSource/Lib_Engine/DxEffect/DxMapBlend.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.cpp)

- `ClCompile` `DxEffect\DxMapBlendSaveLoad.cpp` → [RanSource/Lib_Engine/DxEffect/DxMapBlendSaveLoad.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlendSaveLoad.cpp)

- `ClCompile` `DxEffect\DxMapEditMan.cpp` → [RanSource/Lib_Engine/DxEffect/DxMapEditMan.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditMan.cpp)

- `ClCompile` `DxEffect\DxMapEditManEx.cpp` → [RanSource/Lib_Engine/DxEffect/DxMapEditManEx.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditManEx.cpp)

- `ClCompile` `DxEffect\DxMapEditManGrid.cpp` → [RanSource/Lib_Engine/DxEffect/DxMapEditManGrid.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditManGrid.cpp)

- `ClCompile` `DxEffect\DxMapEditManHeight.cpp` → [RanSource/Lib_Engine/DxEffect/DxMapEditManHeight.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditManHeight.cpp)

- `ClCompile` `DxEffect\DxMapEditManSaveLoad.cpp` → [RanSource/Lib_Engine/DxEffect/DxMapEditManSaveLoad.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditManSaveLoad.cpp)

- `ClCompile` `DxEffect\DxMapEditManThread.cpp` → [RanSource/Lib_Engine/DxEffect/DxMapEditManThread.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditManThread.cpp)

- `ClCompile` `DxEffect\DxMapEditManTile.cpp` → [RanSource/Lib_Engine/DxEffect/DxMapEditManTile.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapEditManTile.cpp)

- `ClCompile` `DxEffect\DxPiece.cpp` → [RanSource/Lib_Engine/DxEffect/DxPiece.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPiece.cpp)

- `ClCompile` `DxEffect\DxPieceContainer.cpp` → [RanSource/Lib_Engine/DxEffect/DxPieceContainer.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPieceContainer.cpp)

- `ClCompile` `DxEffect\DxPieceEff.cpp` → [RanSource/Lib_Engine/DxEffect/DxPieceEff.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPieceEff.cpp)

- `ClCompile` `DxEffect\DxPieceEffMan.cpp` → [RanSource/Lib_Engine/DxEffect/DxPieceEffMan.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPieceEffMan.cpp)

- `ClCompile` `DxEffect\DxPieceManager.cpp` → [RanSource/Lib_Engine/DxEffect/DxPieceManager.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPieceManager.cpp)

- `ClCompile` `DxEffect\DxPieceMorph.cpp` → [RanSource/Lib_Engine/DxEffect/DxPieceMorph.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPieceMorph.cpp)

- `ClCompile` `DxEffect\DxPieceStaticAni.cpp` → [RanSource/Lib_Engine/DxEffect/DxPieceStaticAni.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPieceStaticAni.cpp)

- `ClCompile` `DxEffect\DxPieceTexEff.cpp` → [RanSource/Lib_Engine/DxEffect/DxPieceTexEff.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxPieceTexEff.cpp)

- `ClCompile` `DxEffect\DxShaderBump.cpp` → [RanSource/Lib_Engine/DxEffect/DxShaderBump.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxShaderBump.cpp)

- `ClCompile` `DxEffect\DxShaderDefault.cpp` → [RanSource/Lib_Engine/DxEffect/DxShaderDefault.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxShaderDefault.cpp)

- `ClCompile` `DxEffect\DxShaderDot3.cpp` → [RanSource/Lib_Engine/DxEffect/DxShaderDot3.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxShaderDot3.cpp)

- `ClCompile` `DxEffect\DxShaderFur.cpp` → [RanSource/Lib_Engine/DxEffect/DxShaderFur.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxShaderFur.cpp)

- `ClCompile` `DxEffect\DxShaderRain.cpp` → [RanSource/Lib_Engine/DxEffect/DxShaderRain.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxShaderRain.cpp)

- `ClCompile` `DxEffect\DxShaderReflect.cpp` → [RanSource/Lib_Engine/DxEffect/DxShaderReflect.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxShaderReflect.cpp)

- `ClCompile` `DxEffect\DxShaderReflection.cpp` → [RanSource/Lib_Engine/DxEffect/DxShaderReflection.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxShaderReflection.cpp)

- `ClCompile` `DxEffect\DxShaderShadow.cpp` → [RanSource/Lib_Engine/DxEffect/DxShaderShadow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxShaderShadow.cpp)

- `ClCompile` `DxEffect\DxShaderSpecular.cpp` → [RanSource/Lib_Engine/DxEffect/DxShaderSpecular.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxShaderSpecular.cpp)

- `ClCompile` `DxEffect\DxShaderStreamSource.cpp` → [RanSource/Lib_Engine/DxEffect/DxShaderStreamSource.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxShaderStreamSource.cpp)

- `ClCompile` `DxEffect\DxShaderToon.cpp` → [RanSource/Lib_Engine/DxEffect/DxShaderToon.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxShaderToon.cpp)

- `ClCompile` `DxEffect\DxStaticMesh.cpp` → [RanSource/Lib_Engine/DxEffect/DxStaticMesh.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMesh.cpp)

- `ClCompile` `DxEffect\DxStaticMeshThread.cpp` → [RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticMeshThread.cpp)

- `ClCompile` `DxEffect\DxStaticPisMan.cpp` → [RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisMan.cpp)

- `ClCompile` `DxEffect\DxStaticPisManEX.cpp` → [RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManEX.cpp)

- `ClCompile` `DxEffect\DxStaticPisManThread.cpp` → [RanSource/Lib_Engine/DxEffect/DxStaticPisManThread.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxStaticPisManThread.cpp)

- `ClCompile` `DxEffect\DxTexEff.cpp` → [RanSource/Lib_Engine/DxEffect/DxTexEff.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEff.cpp)

- `ClCompile` `DxEffect\DxTexEffDiffuse.cpp` → [RanSource/Lib_Engine/DxEffect/DxTexEffDiffuse.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffDiffuse.cpp)

- `ClCompile` `DxEffect\DxTexEffFlowUV.cpp` → [RanSource/Lib_Engine/DxEffect/DxTexEffFlowUV.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffFlowUV.cpp)

- `ClCompile` `DxEffect\DxTexEffMan.cpp` → [RanSource/Lib_Engine/DxEffect/DxTexEffMan.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffMan.cpp)

- `ClCompile` `DxEffect\DxTexEffRotate.cpp` → [RanSource/Lib_Engine/DxEffect/DxTexEffRotate.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffRotate.cpp)

- `ClCompile` `DxEffect\DxTexEffSpecular.cpp` → [RanSource/Lib_Engine/DxEffect/DxTexEffSpecular.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTexEffSpecular.cpp)

- `ClCompile` `DxEffect\DxTextureEff.cpp` → [RanSource/Lib_Engine/DxEffect/DxTextureEff.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTextureEff.cpp)

- `ClCompile` `DxEffect\DxTextureEffDraw.cpp` → [RanSource/Lib_Engine/DxEffect/DxTextureEffDraw.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTextureEffDraw.cpp)

- `ClCompile` `DxEffect\DxTextureEffMan.cpp` → [RanSource/Lib_Engine/DxEffect/DxTextureEffMan.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxTextureEffMan.cpp)

- `ClCompile` `DxEffect\PossasiHLSL.cpp` → [RanSource/Lib_Engine/DxEffect/PossasiHLSL.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/PossasiHLSL.cpp)

- `ClCompile` `DxEffect\TextureSetDXT.cpp` → [RanSource/Lib_Engine/DxEffect/TextureSetDXT.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/TextureSetDXT.cpp)

- `ClCompile` `DxOctree\CollisionContainer.cpp` → [RanSource/Lib_Engine/DxOctree/CollisionContainer.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/CollisionContainer.cpp)

- `ClCompile` `DxOctree\CollisionMap.cpp` → [RanSource/Lib_Engine/DxOctree/CollisionMap.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/CollisionMap.cpp)

- `ClCompile` `DxOctree\CollisionMapCell.cpp` → [RanSource/Lib_Engine/DxOctree/CollisionMapCell.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/CollisionMapCell.cpp)

- `ClCompile` `DxOctree\CollisionMapTree.cpp` → [RanSource/Lib_Engine/DxOctree/CollisionMapTree.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/CollisionMapTree.cpp)

- `ClCompile` `DxOctree\DxLandDef.cpp` → [RanSource/Lib_Engine/DxOctree/DxLandDef.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxLandDef.cpp)

- `ClCompile` `DxOctree\DXLANDEFF.cpp` → [RanSource/Lib_Engine/DxOctree/DXLANDEFF.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDEFF.cpp)

- `ClCompile` `DxOctree\DxLandGateMan.cpp` → [RanSource/Lib_Engine/DxOctree/DxLandGateMan.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxLandGateMan.cpp)

- `ClCompile` `DxOctree\DxLandMan.cpp` → [RanSource/Lib_Engine/DxOctree/DxLandMan.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxLandMan.cpp)

- `ClCompile` `DxOctree\DxLandManSaveLoad.cpp` → [RanSource/Lib_Engine/DxOctree/DxLandManSaveLoad.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxLandManSaveLoad.cpp)

- `ClCompile` `DxOctree\DXLANDSKINOBJ.cpp` → [RanSource/Lib_Engine/DxOctree/DXLANDSKINOBJ.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DXLANDSKINOBJ.cpp)

- `ClCompile` `DxOctree\DxOctree.cpp` → [RanSource/Lib_Engine/DxOctree/DxOctree.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctree.cpp)

- `ClCompile` `DxOctree\DxOctreeBoxCreate.cpp` → [RanSource/Lib_Engine/DxOctree/DxOctreeBoxCreate.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeBoxCreate.cpp)

- `ClCompile` `DxOctree\DxOctreeBoxRegion.cpp` → [RanSource/Lib_Engine/DxOctree/DxOctreeBoxRegion.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeBoxRegion.cpp)

- `ClCompile` `DxOctree\DxOctreeCollision.cpp` → [RanSource/Lib_Engine/DxOctree/DxOctreeCollision.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeCollision.cpp)

- `ClCompile` `DxOctree\DxOctreeMesh.cpp` → [RanSource/Lib_Engine/DxOctree/DxOctreeMesh.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMesh.cpp)

- `ClCompile` `DxOctree\DxOctreeMeshSaveLoad.cpp` → [RanSource/Lib_Engine/DxOctree/DxOctreeMeshSaveLoad.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeMeshSaveLoad.cpp)

- `ClCompile` `DxOctree\DxOctreeSaveLoad.cpp` → [RanSource/Lib_Engine/DxOctree/DxOctreeSaveLoad.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxOctreeSaveLoad.cpp)

- `ClCompile` `DxOctree\DxSetLandMan.cpp` → [RanSource/Lib_Engine/DxOctree/DxSetLandMan.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxOctree/DxSetLandMan.cpp)

- `ClCompile` `Meshs\DxAniBoneScale.cpp` → [RanSource/Lib_Engine/Meshs/DxAniBoneScale.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAniBoneScale.cpp)

- `ClCompile` `Meshs\DxAnimationManager.cpp` → [RanSource/Lib_Engine/Meshs/DxAnimationManager.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAnimationManager.cpp)

- `ClCompile` `Meshs\DxAnimationManagerSaveLoad.cpp` → [RanSource/Lib_Engine/Meshs/DxAnimationManagerSaveLoad.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAnimationManagerSaveLoad.cpp)

- `ClCompile` `Meshs\DxAnimationManagerSetSaveLoad.cpp` → [RanSource/Lib_Engine/Meshs/DxAnimationManagerSetSaveLoad.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAnimationManagerSetSaveLoad.cpp)

- `ClCompile` `Meshs\DxAnimationSaveLoad.cpp` → [RanSource/Lib_Engine/Meshs/DxAnimationSaveLoad.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAnimationSaveLoad.cpp)

- `ClCompile` `Meshs\DxCharPart.cpp` → [RanSource/Lib_Engine/Meshs/DxCharPart.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxCharPart.cpp)

- `ClCompile` `Meshs\DxDecal.cpp` → [RanSource/Lib_Engine/Meshs/DxDecal.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxDecal.cpp)

- `ClCompile` `Meshs\DxFrameMesh.cpp` → [RanSource/Lib_Engine/Meshs/DxFrameMesh.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxFrameMesh.cpp)

- `ClCompile` `Meshs\DxFrameMeshCollision.cpp` → [RanSource/Lib_Engine/Meshs/DxFrameMeshCollision.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxFrameMeshCollision.cpp)

- `ClCompile` `Meshs\DxFrameMeshDraw.cpp` → [RanSource/Lib_Engine/Meshs/DxFrameMeshDraw.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxFrameMeshDraw.cpp)

- `ClCompile` `Meshs\DxFrameMeshExtr.cpp` → [RanSource/Lib_Engine/Meshs/DxFrameMeshExtr.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxFrameMeshExtr.cpp)

- `ClCompile` `Meshs\DxFrameMeshMethod.cpp` → [RanSource/Lib_Engine/Meshs/DxFrameMeshMethod.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxFrameMeshMethod.cpp)

- `ClCompile` `Meshs\DxFrameMeshSetSaveLoad.cpp` → [RanSource/Lib_Engine/Meshs/DxFrameMeshSetSaveLoad.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxFrameMeshSetSaveLoad.cpp)

- `ClCompile` `Meshs\DxFrameMeshToOctree.cpp` → [RanSource/Lib_Engine/Meshs/DxFrameMeshToOctree.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxFrameMeshToOctree.cpp)

- `ClCompile` `Meshs\DxFrameSaveLoad.cpp` → [RanSource/Lib_Engine/Meshs/DxFrameSaveLoad.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxFrameSaveLoad.cpp)

- `ClCompile` `Meshs\DxMaterial.cpp` → [RanSource/Lib_Engine/Meshs/DxMaterial.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterial.cpp)

- `ClCompile` `Meshs\DxMaterialHLSL.cpp` → [RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMaterialHLSL.cpp)

- `ClCompile` `Meshs\DxMeshesSaveLoad.cpp` → [RanSource/Lib_Engine/Meshs/DxMeshesSaveLoad.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxMeshesSaveLoad.cpp)

- `ClCompile` `Meshs\DxReplaceContainer.cpp` → [RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainer.cpp)

- `ClCompile` `Meshs\DxReplaceContainerSaveLoad.cpp` → [RanSource/Lib_Engine/Meshs/DxReplaceContainerSaveLoad.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainerSaveLoad.cpp)

- `ClCompile` `Meshs\DxReplaceContainerSetSaveLoad.cpp` → [RanSource/Lib_Engine/Meshs/DxReplaceContainerSetSaveLoad.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxReplaceContainerSetSaveLoad.cpp)

- `ClCompile` `Meshs\DxSimpleMeshMan.cpp` → [RanSource/Lib_Engine/Meshs/DxSimpleMeshMan.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSimpleMeshMan.cpp)

- `ClCompile` `Meshs\DxSkinAniControl.cpp` → [RanSource/Lib_Engine/Meshs/DxSkinAniControl.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniControl.cpp)

- `ClCompile` `Meshs\DxSkinAniMan.cpp` → [RanSource/Lib_Engine/Meshs/DxSkinAniMan.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniMan.cpp)

- `ClCompile` `Meshs\DxSkinAniManSaveLoad.cpp` → [RanSource/Lib_Engine/Meshs/DxSkinAniManSaveLoad.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniManSaveLoad.cpp)

- `ClCompile` `Meshs\DxSkinAniManThread.cpp` → [RanSource/Lib_Engine/Meshs/DxSkinAniManThread.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinAniManThread.cpp)

- `ClCompile` `Meshs\DxSkinChar.cpp` → [RanSource/Lib_Engine/Meshs/DxSkinChar.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinChar.cpp)

- `ClCompile` `Meshs\DxSkinCharData.cpp` → [RanSource/Lib_Engine/Meshs/DxSkinCharData.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinCharData.cpp)

- `ClCompile` `Meshs\DxSkinDataDummy.cpp` → [RanSource/Lib_Engine/Meshs/DxSkinDataDummy.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinDataDummy.cpp)

- `ClCompile` `Meshs\DxSkinMesh9.cpp` → [RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9.cpp)

- `ClCompile` `Meshs\DxSkinMesh9_NORMAL.cpp` → [RanSource/Lib_Engine/Meshs/DxSkinMesh9_NORMAL.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMesh9_NORMAL.cpp)

- `ClCompile` `Meshs\DxSkinMeshCartoon.cpp` → [RanSource/Lib_Engine/Meshs/DxSkinMeshCartoon.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshCartoon.cpp)

- `ClCompile` `Meshs\DxSkinMeshContainer9.cpp` → [RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.cpp)

- `ClCompile` `Meshs\DxSkinMeshDraw9.cpp` → [RanSource/Lib_Engine/Meshs/DxSkinMeshDraw9.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshDraw9.cpp)

- `ClCompile` `Meshs\DxSkinMeshLoad9.cpp` → [RanSource/Lib_Engine/Meshs/DxSkinMeshLoad9.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshLoad9.cpp)

- `ClCompile` `Meshs\DxSkinMeshMan.cpp` → [RanSource/Lib_Engine/Meshs/DxSkinMeshMan.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshMan.cpp)

- `ClCompile` `Meshs\DxSkinObject.cpp` → [RanSource/Lib_Engine/Meshs/DxSkinObject.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinObject.cpp)

- `ClCompile` `Meshs\DxSkinPieceContainer.cpp` → [RanSource/Lib_Engine/Meshs/DxSkinPieceContainer.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinPieceContainer.cpp)

- `ClCompile` `Meshs\DxSkinVB_ATT.cpp` → [RanSource/Lib_Engine/Meshs/DxSkinVB_ATT.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinVB_ATT.cpp)

- `ClCompile` `Meshs\DxSMeshContainerLoad.cpp` → [RanSource/Lib_Engine/Meshs/DxSMeshContainerLoad.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshContainerLoad.cpp)

- `ClCompile` `Meshs\DxSMeshContainerLOD.cpp` → [RanSource/Lib_Engine/Meshs/DxSMeshContainerLOD.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshContainerLOD.cpp)

- `ClCompile` `Meshs\DxSMeshContainerToon.cpp` → [RanSource/Lib_Engine/Meshs/DxSMeshContainerToon.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshContainerToon.cpp)

- `ClCompile` `Meshs\DxSMeshDATA.cpp` → [RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp)

- `ClCompile` `Meshs\NsSMeshSceneGraph.cpp` → [RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/NsSMeshSceneGraph.cpp)

- `ClCompile` `Meshs\SAnimation.cpp` → [RanSource/Lib_Engine/Meshs/SAnimation.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/SAnimation.cpp)

- `ClCompile` `DxSound\BgmSound.cpp` → [RanSource/Lib_Engine/DxSound/BgmSound.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSound.cpp)

- `ClCompile` `DxSound\BgmSoundData.cpp` → [RanSource/Lib_Engine/DxSound/BgmSoundData.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSoundData.cpp)

- `ClCompile` `DxSound\BgmSoundEx.cpp` → [RanSource/Lib_Engine/DxSound/BgmSoundEx.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/BgmSoundEx.cpp)

- `ClCompile` `DxSound\CharacterSound.cpp` → [RanSource/Lib_Engine/DxSound/CharacterSound.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/CharacterSound.cpp)

- `ClCompile` `DxSound\DxSoundLib.cpp` → [RanSource/Lib_Engine/DxSound/DxSoundLib.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/DxSoundLib.cpp)

- `ClCompile` `DxSound\DxSoundMan.cpp` → [RanSource/Lib_Engine/DxSound/DxSoundMan.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/DxSoundMan.cpp)

- `ClCompile` `DxSound\MovableSound.cpp` → [RanSource/Lib_Engine/DxSound/MovableSound.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/MovableSound.cpp)

- `ClCompile` `DxSound\StaticSoundMan.cpp` → [RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundMan.cpp)

- `ClCompile` `DxSound\StaticSoundManEx.cpp` → [RanSource/Lib_Engine/DxSound/StaticSoundManEx.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/StaticSoundManEx.cpp)

- `ClCompile` `DxSound\SuperSound.cpp` → [RanSource/Lib_Engine/DxSound/SuperSound.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxSound/SuperSound.cpp)

- `ClCompile` `DxResponseMan.cpp` → [RanSource/Lib_Engine/DxResponseMan.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxResponseMan.cpp)

- `ClCompile` `DxCommon\Collision.cpp` → [RanSource/Lib_Engine/DxCommon/Collision.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/Collision.cpp)

- `ClCompile` `DxCommon\CollisionAABBTree.cpp` → [RanSource/Lib_Engine/DxCommon/CollisionAABBTree.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/CollisionAABBTree.cpp)

- `ClCompile` `DxCommon\d3dfont.cpp` → [RanSource/Lib_Engine/DxCommon/d3dfont.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/d3dfont.cpp)

- `ClCompile` `DxCommon\D3DFontX.cpp` → [RanSource/Lib_Engine/DxCommon/D3DFontX.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/D3DFontX.cpp)

- `ClCompile` `DxCommon\DebugSet.cpp` → [RanSource/Lib_Engine/DxCommon/DebugSet.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DebugSet.cpp)

- `ClCompile` `DxCommon\DxBackUpRendTarget.cpp` → [RanSource/Lib_Engine/DxCommon/DxBackUpRendTarget.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxBackUpRendTarget.cpp)

- `ClCompile` `DxCommon\DxCamAniMan.cpp` → [RanSource/Lib_Engine/DxCommon/DxCamAniMan.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxCamAniMan.cpp)

- `ClCompile` `DxCommon\DxClubMan.cpp` → [RanSource/Lib_Engine/DxCommon/DxClubMan.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxClubMan.cpp)

- `ClCompile` `DxCommon\DxCubeMap.cpp` → [RanSource/Lib_Engine/DxCommon/DxCubeMap.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxCubeMap.cpp)

- `ClCompile` `DxCommon\DxCursor.cpp` → [RanSource/Lib_Engine/DxCommon/DxCursor.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxCursor.cpp)

- `ClCompile` `DxCommon\DxCustomTypes.cpp` → [RanSource/Lib_Engine/DxCommon/DxCustomTypes.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxCustomTypes.cpp)

- `ClCompile` `DxCommon\DxDynamicVB.cpp` → [RanSource/Lib_Engine/DxCommon/DxDynamicVB.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxDynamicVB.cpp)

- `ClCompile` `DxCommon\DxEditBox.cpp` → [RanSource/Lib_Engine/DxCommon/DxEditBox.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEditBox.cpp)

- `ClCompile` `DxCommon\DxEditMat.cpp` → [RanSource/Lib_Engine/DxCommon/DxEditMat.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEditMat.cpp)

- `ClCompile` `DxCommon\DxEffToTexMan.cpp` → [RanSource/Lib_Engine/DxCommon/DxEffToTexMan.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEffToTexMan.cpp)

- `ClCompile` `DxCommon\DxEnvironment.cpp` → [RanSource/Lib_Engine/DxCommon/DxEnvironment.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxEnvironment.cpp)

- `ClCompile` `DxCommon\DxFogMan.cpp` → [RanSource/Lib_Engine/DxCommon/DxFogMan.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxFogMan.cpp)

- `ClCompile` `DxCommon\DxFontMan.cpp` → [RanSource/Lib_Engine/DxCommon/DxFontMan.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxFontMan.cpp)

- `ClCompile` `DxCommon\DxGlowMan.cpp` → [RanSource/Lib_Engine/DxCommon/DxGlowMan.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGlowMan.cpp)

- `ClCompile` `DxCommon\DxGrapUtils.cpp` → [RanSource/Lib_Engine/DxCommon/DxGrapUtils.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxGrapUtils.cpp)

- `ClCompile` `DxCommon\DxInputDevice.cpp` → [RanSource/Lib_Engine/DxCommon/DxInputDevice.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxInputDevice.cpp)

- `ClCompile` `DxCommon\DxLightMan.cpp` → [RanSource/Lib_Engine/DxCommon/DxLightMan.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxLightMan.cpp)

- `ClCompile` `DxCommon\DxLightManSetSaveLoad.cpp` → [RanSource/Lib_Engine/DxCommon/DxLightManSetSaveLoad.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxLightManSetSaveLoad.cpp)

- `ClCompile` `DxCommon\DxMeshTexMan.cpp` → [RanSource/Lib_Engine/DxCommon/DxMeshTexMan.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMeshTexMan.cpp)

- `ClCompile` `DxCommon\DxMethods.cpp` → [RanSource/Lib_Engine/DxCommon/DxMethods.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp)

- `ClCompile` `DxCommon\DxObjectMRS.cpp` → [RanSource/Lib_Engine/DxCommon/DxObjectMRS.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.cpp)

- `ClCompile` `DxCommon\DxObjectMRS_MOVE.cpp` → [RanSource/Lib_Engine/DxCommon/DxObjectMRS_MOVE.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS_MOVE.cpp)

- `ClCompile` `DxCommon\DxObjectMRS_ROTATE.cpp` → [RanSource/Lib_Engine/DxCommon/DxObjectMRS_ROTATE.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS_ROTATE.cpp)

- `ClCompile` `DxCommon\DxObjectMRS_SCALE.cpp` → [RanSource/Lib_Engine/DxCommon/DxObjectMRS_SCALE.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS_SCALE.cpp)

- `ClCompile` `DxCommon\DxPhysical.cpp` → [RanSource/Lib_Engine/DxCommon/DxPhysical.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPhysical.cpp)

- `ClCompile` `DxCommon\DxPostProcess.cpp` → [RanSource/Lib_Engine/DxCommon/DxPostProcess.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxPostProcess.cpp)

- `ClCompile` `DxCommon\DxQUADTree.cpp` → [RanSource/Lib_Engine/DxCommon/DxQUADTree.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxQUADTree.cpp)

- `ClCompile` `DxCommon\DxRenderStates.cpp` → [RanSource/Lib_Engine/DxCommon/DxRenderStates.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxRenderStates.cpp)

- `ClCompile` `DxCommon\DxSequenceUV.cpp` → [RanSource/Lib_Engine/DxCommon/DxSequenceUV.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSequenceUV.cpp)

- `ClCompile` `DxCommon\DxShadowMap.cpp` → [RanSource/Lib_Engine/DxCommon/DxShadowMap.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxShadowMap.cpp)

- `ClCompile` `DxCommon\DxSkyBase.cpp` → [RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyBase.cpp)

- `ClCompile` `DxCommon\DxSkyCloud.cpp` → [RanSource/Lib_Engine/DxCommon/DxSkyCloud.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyCloud.cpp)

- `ClCompile` `DxCommon\DxSkyMan.cpp` → [RanSource/Lib_Engine/DxCommon/DxSkyMan.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyMan.cpp)

- `ClCompile` `DxCommon\DxSkyManDayNight.cpp` → [RanSource/Lib_Engine/DxCommon/DxSkyManDayNight.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManDayNight.cpp)

- `ClCompile` `DxCommon\DxSkyManEtc.cpp` → [RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEtc.cpp)

- `ClCompile` `DxCommon\DxSkyManEx.cpp` → [RanSource/Lib_Engine/DxCommon/DxSkyManEx.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSkyManEx.cpp)

- `ClCompile` `DxCommon\DxSurfaceTex.cpp` → [RanSource/Lib_Engine/DxCommon/DxSurfaceTex.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxSurfaceTex.cpp)

- `ClCompile` `DxCommon\DxViewPort.cpp` → [RanSource/Lib_Engine/DxCommon/DxViewPort.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxViewPort.cpp)

- `ClCompile` `DxCommon\DxViewPortSetCamera.cpp` → [RanSource/Lib_Engine/DxCommon/DxViewPortSetCamera.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxViewPortSetCamera.cpp)

- `ClCompile` `DxCommon\DxWeatherMan.cpp` → [RanSource/Lib_Engine/DxCommon/DxWeatherMan.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherMan.cpp)

- `ClCompile` `DxCommon\DxWeatherManEx.cpp` → [RanSource/Lib_Engine/DxCommon/DxWeatherManEx.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherManEx.cpp)

- `ClCompile` `DxCommon\DxWeatherManSnow.cpp` → [RanSource/Lib_Engine/DxCommon/DxWeatherManSnow.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxWeatherManSnow.cpp)

- `ClCompile` `DxCommon\EditMeshs.cpp` → [RanSource/Lib_Engine/DxCommon/EditMeshs.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/EditMeshs.cpp)

- `ClCompile` `DxCommon\GammaControl.cpp` → [RanSource/Lib_Engine/DxCommon/GammaControl.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/GammaControl.cpp)

- `ClCompile` `DxCommon\MatrixDecompose.cpp` → [RanSource/Lib_Engine/DxCommon/MatrixDecompose.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/MatrixDecompose.cpp)

- `ClCompile` `DxCommon\MemoryTexture.cpp` → [RanSource/Lib_Engine/DxCommon/MemoryTexture.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/MemoryTexture.cpp)

- `ClCompile` `DxCommon\NsCollisionMap.cpp` → [RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsCollisionMap.cpp)

- `ClCompile` `DxCommon\NsOCTree.cpp` → [RanSource/Lib_Engine/DxCommon/NsOCTree.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTree.cpp)

- `ClCompile` `DxCommon\NsOCTreeSaveLoad.cpp` → [RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOCTreeSaveLoad.cpp)

- `ClCompile` `DxCommon\NsOptimizeMesh.cpp` → [RanSource/Lib_Engine/DxCommon/NsOptimizeMesh.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/NsOptimizeMesh.cpp)

- `ClCompile` `DxCommon\TextureManager.cpp` → [RanSource/Lib_Engine/DxCommon/TextureManager.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/TextureManager.cpp)

- `ClCompile` `G-Logic\GLDefine.cpp` → [RanSource/Lib_Engine/G-Logic/GLDefine.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDefine.cpp)

- `ClCompile` `G-Logic\GLogic.cpp` → [RanSource/Lib_Engine/G-Logic/GLogic.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLogic.cpp)

- `ClCompile` `G-Logic\GLPeriod.cpp` → [RanSource/Lib_Engine/G-Logic/GLPeriod.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLPeriod.cpp)

- `ClCompile` `G-Logic\GLQuadTree.cpp` → [RanSource/Lib_Engine/G-Logic/GLQuadTree.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.cpp)

- `ClCompile` `Hash\CHash.cpp` → [RanSource/Lib_Engine/Hash/CHash.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Hash/CHash.cpp)

- `ClCompile` `Hash\CRC32.cpp` → [RanSource/Lib_Engine/Hash/CRC32.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Hash/CRC32.cpp)

- `ClCompile` `Hash\gosthash.cpp` → [RanSource/Lib_Engine/Hash/gosthash.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Hash/gosthash.cpp)

- `ClCompile` `Hash\md2.cpp` → [RanSource/Lib_Engine/Hash/md2.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Hash/md2.cpp)

- `ClCompile` `Hash\md4.cpp` → [RanSource/Lib_Engine/Hash/md4.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Hash/md4.cpp)

- `ClCompile` `Hash\md5.cpp` → [RanSource/Lib_Engine/Hash/md5.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Hash/md5.cpp)

- `ClCompile` `Hash\sha1.cpp` → [RanSource/Lib_Engine/Hash/sha1.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Hash/sha1.cpp)

- `ClCompile` `Hash\sha2.cpp` → [RanSource/Lib_Engine/Hash/sha2.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Hash/sha2.cpp)

- `ClCompile` `NaviMesh\actor.cpp` → [RanSource/Lib_Engine/NaviMesh/actor.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/actor.cpp)

- `ClCompile` `NaviMesh\navagationtree.cpp` → [RanSource/Lib_Engine/NaviMesh/navagationtree.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navagationtree.cpp)

- `ClCompile` `NaviMesh\navigationcell.cpp` → [RanSource/Lib_Engine/NaviMesh/navigationcell.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.cpp)

- `ClCompile` `NaviMesh\navigationmesh.cpp` → [RanSource/Lib_Engine/NaviMesh/navigationmesh.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.cpp)

- `ClCompile` `NaviMesh\Navigations.cpp` → [RanSource/Lib_Engine/NaviMesh/Navigations.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/Navigations.cpp)

- `ClCompile` `NaviMesh\NavigationSaveLoad.cpp` → [RanSource/Lib_Engine/NaviMesh/NavigationSaveLoad.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/NavigationSaveLoad.cpp)

- `ClCompile` `TextTexture\TextColor.cpp` → [RanSource/Lib_Engine/TextTexture/TextColor.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextColor.cpp)

- `ClCompile` `TextTexture\TextGroup.cpp` → [RanSource/Lib_Engine/TextTexture/TextGroup.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextGroup.cpp)

- `ClCompile` `TextTexture\TextNode.cpp` → [RanSource/Lib_Engine/TextTexture/TextNode.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextNode.cpp)

- `ClCompile` `TextTexture\TextObject.cpp` → [RanSource/Lib_Engine/TextTexture/TextObject.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextObject.cpp)

- `ClCompile` `TextTexture\TextTexture.cpp` → [RanSource/Lib_Engine/TextTexture/TextTexture.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture.cpp)

- `ClCompile` `TextTexture\TextTexture16.cpp` → [RanSource/Lib_Engine/TextTexture/TextTexture16.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture16.cpp)

- `ClCompile` `TextTexture\TextTexture32.cpp` → [RanSource/Lib_Engine/TextTexture/TextTexture32.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextTexture32.cpp)

- `ClCompile` `TextTexture\TextUtil.cpp` → [RanSource/Lib_Engine/TextTexture/TextUtil.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/TextTexture/TextUtil.cpp)

- `ClCompile` `Utils\BlockProg.cpp` → [RanSource/Lib_Engine/Utils/BlockProg.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/BlockProg.cpp)

- `ClCompile` `Utils\DaumGameParameter.cpp` → [RanSource/Lib_Engine/Utils/DaumGameParameter.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/DaumGameParameter.cpp)

- `ClCompile` `Utils\ExceptionHandler.cpp` → [RanSource/Lib_Engine/Utils/ExceptionHandler.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/ExceptionHandler.cpp)

- `ClCompile` `Utils\GetWinVer.cpp` → [RanSource/Lib_Engine/Utils/GetWinVer.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/GetWinVer.cpp)

- `ClCompile` `Utils\HPro.cpp` → [RanSource/Lib_Engine/Utils/HPro.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/HPro.cpp)

- `ClCompile` `Utils\MinBugTrap.cpp` → [RanSource/Lib_Engine/Utils/MinBugTrap.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/MinBugTrap.cpp)

- `ClCompile` `Utils\MiniVersion.cpp` → [RanSource/Lib_Engine/Utils/MiniVersion.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/MiniVersion.cpp)

- `ClCompile` `Utils\RanFilter.cpp` → [RanSource/Lib_Engine/Utils/RanFilter.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/RanFilter.cpp)

- `ClCompile` `Utils\RANPARAM.cpp` → [RanSource/Lib_Engine/Utils/RANPARAM.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/RANPARAM.cpp)

- `ClCompile` `Utils\RANPARAM_FEATURE.cpp` → [RanSource/Lib_Engine/Utils/RANPARAM_FEATURE.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/RANPARAM_FEATURE.cpp)

- `ClCompile` `Utils\RANPARAM_MAIN.cpp` → [RanSource/Lib_Engine/Utils/RANPARAM_MAIN.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/RANPARAM_MAIN.cpp)

- `ClCompile` `Utils\RANPARAM_OPTION.cpp` → [RanSource/Lib_Engine/Utils/RANPARAM_OPTION.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/RANPARAM_OPTION.cpp)

- `ClCompile` `Utils\RANPARAM_PROFILE.cpp` → [RanSource/Lib_Engine/Utils/RANPARAM_PROFILE.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/RANPARAM_PROFILE.cpp)

- `ClCompile` `Utils\RegFunction.cpp` → [RanSource/Lib_Engine/Utils/RegFunction.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/RegFunction.cpp)

- `ClCompile` `Utils\SimpleProcessAPI.cpp` → [RanSource/Lib_Engine/Utils/SimpleProcessAPI.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/SimpleProcessAPI.cpp)

- `ClCompile` `Utils\Slangfilter.cpp` → [RanSource/Lib_Engine/Utils/Slangfilter.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/Slangfilter.cpp)

- `ClCompile` `Utils\SoundSourceMan.cpp` → [RanSource/Lib_Engine/Utils/SoundSourceMan.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/SoundSourceMan.cpp)

- `ClCompile` `Utils\webbrowser2.cpp` → [RanSource/Lib_Engine/Utils/webbrowser2.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Utils/webbrowser2.cpp)
