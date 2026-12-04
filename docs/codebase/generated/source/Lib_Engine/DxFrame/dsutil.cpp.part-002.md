# RanSource/Lib_Engine/DxFrame/dsutil.cpp — part 2

[Back to file index](dsutil.cpp.md)

- [L1063](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1063) **assignment_expression** `hr = m_pWaveFile->ResetFile()`
- [L1063](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1063) **call_expression** `FAILED( hr = m_pWaveFile->ResetFile() )`
- [L1063](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1063) **call_expression** `m_pWaveFile->ResetFile()`
- [L1063](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1063) **if_statement** `if( FAILED( hr = m_pWaveFile->ResetFile() ) )`
- [L1064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1064) **call_expression** `DXTRACE_ERR( TEXT("<string>"), hr )`
- [L1064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1064) **call_expression** `TEXT("<string>")`
- [L1064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1064) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), hr );`
- [L1066](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1066) **binary_expression** `(BYTE*)pDSLockedBuffer + dwReadSoFar`
- [L1066](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1066) **cast_expression** `(BYTE*)pDSLockedBuffer`
- [L1066](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1066) **if_statement** `if( FAILED( hr = m_pWaveFile->Read( (BYTE*)pDSLockedBuffer + dwReadSoFar, dwDSLockedBufferSize - dwReadSoFar, &dwBytesWrittenToBuffer ) ) )`
- [L1066–1068](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1066-L1068) **assignment_expression** `hr = m_pWaveFile->Read( (BYTE*)pDSLockedBuffer + dwReadSoFar, dwDSLockedBufferSize - dwReadSoFar, &dwBytesWrittenToBuffer )`
- [L1066–1068](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1066-L1068) **call_expression** `FAILED( hr = m_pWaveFile->Read( (BYTE*)pDSLockedBuffer + dwReadSoFar, dwDSLockedBufferSize - dwReadSoFar, &dwBytesWrittenToBuffer ) )`
- [L1066–1068](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1066-L1068) **call_expression** `m_pWaveFile->Read( (BYTE*)pDSLockedBuffer + dwReadSoFar, dwDSLockedBufferSize - dwReadSoFar, &dwBytesWrittenToBuffer )`
- [L1067](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1067) **binary_expression** `dwDSLockedBufferSize - dwReadSoFar`
- [L1069](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1069) **call_expression** `DXTRACE_ERR( TEXT("<string>"), hr )`
- [L1069](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1069) **call_expression** `TEXT("<string>")`
- [L1069](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1069) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), hr );`
- [L1071](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1071) **assignment_expression** `dwReadSoFar += dwBytesWrittenToBuffer`
- [L1077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1077) **call_expression** `m_apDSBuffer[0]->Unlock( pDSLockedBuffer, dwDSLockedBufferSize, NULL, 0 )`
- [L1083](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1083) **assignment_expression** `hr = m_apDSBuffer[0]->GetCurrentPosition( &dwCurrentPlayPos, NULL )`
- [L1083](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1083) **call_expression** `FAILED( hr = m_apDSBuffer[0]->GetCurrentPosition( &dwCurrentPlayPos, NULL ) )`
- [L1083](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1083) **call_expression** `m_apDSBuffer[0]->GetCurrentPosition( &dwCurrentPlayPos, NULL )`
- [L1083](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1083) **if_statement** `if( FAILED( hr = m_apDSBuffer[0]->GetCurrentPosition( &dwCurrentPlayPos, NULL ) ) )`
- [L1084](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1084) **call_expression** `DXTRACE_ERR( TEXT("<string>"), hr )`
- [L1084](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1084) **call_expression** `TEXT("<string>")`
- [L1084](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1084) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), hr );`
- [L1087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1087) **binary_expression** `dwCurrentPlayPos < m_dwLastPlayPos`
- [L1087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1087) **if_statement** `if( dwCurrentPlayPos < m_dwLastPlayPos )`
- [L1088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1088) **assignment_expression** `dwPlayDelta = ( m_dwDSBufferSize - m_dwLastPlayPos ) + dwCurrentPlayPos`
- [L1088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1088) **binary_expression** `( m_dwDSBufferSize - m_dwLastPlayPos ) + dwCurrentPlayPos`
- [L1088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1088) **binary_expression** `m_dwDSBufferSize - m_dwLastPlayPos`
- [L1090](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1090) **assignment_expression** `dwPlayDelta = dwCurrentPlayPos - m_dwLastPlayPos`
- [L1090](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1090) **binary_expression** `dwCurrentPlayPos - m_dwLastPlayPos`
- [L1092](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1092) **assignment_expression** `m_dwPlayProgress += dwPlayDelta`
- [L1093](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1093) **assignment_expression** `m_dwLastPlayPos = dwCurrentPlayPos`
- [L1097](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1097) **if_statement** `if( m_bFillNextNotificationWithSilence )`
- [L1100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1100) **binary_expression** `m_dwPlayProgress >= m_pWaveFile->GetSize()`
- [L1100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1100) **call_expression** `m_pWaveFile->GetSize()`
- [L1100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1100) **if_statement** `if( m_dwPlayProgress >= m_pWaveFile->GetSize() )`
- [L1102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1102) **call_expression** `m_apDSBuffer[0]->Stop()`
- [L1107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1107) **assignment_expression** `m_dwNextWriteOffset += dwDSLockedBufferSize`
- [L1108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1108) **assignment_expression** `m_dwNextWriteOffset %= m_dwDSBufferSize`
- [L1110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1110) **return_statement** `return S_OK;`


### CStreamingSound::Reset — [L1120–1147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1120-L1147)

`HRESULT CStreamingSound::Reset()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1124) **binary_expression** `m_apDSBuffer[0] == NULL`
- [L1124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1124) **binary_expression** `m_apDSBuffer[0] == NULL \|\| m_pWaveFile == NULL`
- [L1124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1124) **binary_expression** `m_pWaveFile == NULL`
- [L1124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1124) **if_statement** `if( m_apDSBuffer[0] == NULL \|\| m_pWaveFile == NULL )`
- [L1125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1125) **return_statement** `return CO_E_NOTINITIALIZED;`
- [L1127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1127) **assignment_expression** `m_dwLastPlayPos = 0`
- [L1128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1128) **assignment_expression** `m_dwPlayProgress = 0`
- [L1129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1129) **assignment_expression** `m_dwNextWriteOffset = 0`
- [L1130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1130) **assignment_expression** `m_bFillNextNotificationWithSilence = FALSE`
- [L1134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1134) **assignment_expression** `hr = RestoreBuffer( m_apDSBuffer[0], &bRestored )`
- [L1134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1134) **call_expression** `FAILED( hr = RestoreBuffer( m_apDSBuffer[0], &bRestored ) )`
- [L1134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1134) **call_expression** `RestoreBuffer( m_apDSBuffer[0], &bRestored )`
- [L1134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1134) **if_statement** `if( FAILED( hr = RestoreBuffer( m_apDSBuffer[0], &bRestored ) ) )`
- [L1135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1135) **call_expression** `DXTRACE_ERR( TEXT("<string>"), hr )`
- [L1135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1135) **call_expression** `TEXT("<string>")`
- [L1135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1135) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), hr );`
- [L1137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1137) **if_statement** `if( bRestored )`
- [L1140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1140) **assignment_expression** `hr = FillBufferWithSound( m_apDSBuffer[0], FALSE )`
- [L1140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1140) **call_expression** `FAILED( hr = FillBufferWithSound( m_apDSBuffer[0], FALSE ) )`
- [L1140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1140) **call_expression** `FillBufferWithSound( m_apDSBuffer[0], FALSE )`
- [L1140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1140) **if_statement** `if( FAILED( hr = FillBufferWithSound( m_apDSBuffer[0], FALSE ) ) )`
- [L1141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1141) **call_expression** `DXTRACE_ERR( TEXT("<string>"), hr )`
- [L1141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1141) **call_expression** `TEXT("<string>")`
- [L1141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1141) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), hr );`
- [L1144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1144) **call_expression** `m_pWaveFile->ResetFile()`
- [L1146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1146) **call_expression** `m_apDSBuffer[0]->SetCurrentPosition( 0L )`
- [L1146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1146) **return_statement** `return m_apDSBuffer[0]->SetCurrentPosition( 0L );`


### CWaveFile::CWaveFile — [L1158–1165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1158-L1165)

`CWaveFile::CWaveFile()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1160) **assignment_expression** `m_pwfx = NULL`
- [L1161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1161) **assignment_expression** `m_hmmio = NULL`
- [L1162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1162) **assignment_expression** `m_pResourceBuffer = NULL`
- [L1163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1163) **assignment_expression** `m_dwSize = 0`
- [L1164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1164) **assignment_expression** `m_bIsReadingFromMemory = FALSE`


### CWaveFile::~CWaveFile — [L1174–1180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1174-L1180)

`CWaveFile::~CWaveFile()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1176) **call_expression** `Close()`
- [L1178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1178) **if_statement** `if( !m_bIsReadingFromMemory )`
- [L1178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1178) **unary_expression** `!m_bIsReadingFromMemory`
- [L1179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1179) **call_expression** `SAFE_DELETE_ARRAY( m_pwfx )`


### CWaveFile::Open — [L1189–1278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1189-L1278)

`HRESULT CWaveFile::Open( LPTSTR strFileName, WAVEFORMATEX* pwfx, DWORD dwFlags )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1193) **assignment_expression** `m_dwFlags = dwFlags`
- [L1194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1194) **assignment_expression** `m_bIsReadingFromMemory = FALSE`
- [L1196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1196) **binary_expression** `m_dwFlags == WAVEFILE_READ`
- [L1196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1196) **if_statement** `if( m_dwFlags == WAVEFILE_READ )`
- [L1198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1198) **binary_expression** `strFileName == NULL`
- [L1198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1198) **if_statement** `if( strFileName == NULL )`
- [L1199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1199) **return_statement** `return E_INVALIDARG;`
- [L1200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1200) **call_expression** `SAFE_DELETE_ARRAY( m_pwfx )`
- [L1202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1202) **assignment_expression** `m_hmmio = mmioOpen( strFileName, NULL, MMIO_READ )`
- [L1202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1202) **call_expression** `mmioOpen( strFileName, NULL, MMIO_READ )`
- [L1203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1203) **if_statement** `if( !m_hmmio )`
- [L1203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1203) **unary_expression** `!m_hmmio`
- [L1205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1205) **return_statement** `return E_FAIL;`
- [L1207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1207) **call_expression** `mmioClose( m_hmmio, 0 )`
- [L1209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1209) **assignment_expression** `m_hmmio = mmioOpen( strFileName, NULL, MMIO_ALLOCBUF \| MMIO_READ )`
- [L1209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1209) **binary_expression** `MMIO_ALLOCBUF \| MMIO_READ`
- [L1209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1209) **call_expression** `mmioOpen( strFileName, NULL, MMIO_ALLOCBUF \| MMIO_READ )`
- [L1211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1211) **binary_expression** `NULL == m_hmmio`
- [L1211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1211) **if_statement** `if( NULL == m_hmmio )`
- [L1219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1219) **assignment_expression** `hResInfo = FindResource( NULL, strFileName, TEXT("<string>") )`
- [L1219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1219) **binary_expression** `NULL == ( hResInfo = FindResource( NULL, strFileName, TEXT("<string>") ) )`
- [L1219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1219) **call_expression** `FindResource( NULL, strFileName, TEXT("<string>") )`
- [L1219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1219) **call_expression** `TEXT("<string>")`
- [L1219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1219) **if_statement** `if( NULL == ( hResInfo = FindResource( NULL, strFileName, TEXT("<string>") ) ) )`
- [L1221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1221) **assignment_expression** `hResInfo = FindResource( NULL, strFileName, TEXT("<string>") )`
- [L1221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1221) **binary_expression** `NULL == ( hResInfo = FindResource( NULL, strFileName, TEXT("<string>") ) )`
- [L1221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1221) **call_expression** `FindResource( NULL, strFileName, TEXT("<string>") )`
- [L1221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1221) **call_expression** `TEXT("<string>")`
- [L1221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1221) **if_statement** `if( NULL == ( hResInfo = FindResource( NULL, strFileName, TEXT("<string>") ) ) )`
- [L1222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1222) **call_expression** `DXTRACE_ERR( TEXT("<string>"), E_FAIL )`
- [L1222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1222) **call_expression** `TEXT("<string>")`
- [L1222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1222) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), E_FAIL );`
- [L1225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1225) **assignment_expression** `hResData = LoadResource( NULL, hResInfo )`
- [L1225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1225) **binary_expression** `NULL == ( hResData = LoadResource( NULL, hResInfo ) )`
- [L1225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1225) **call_expression** `LoadResource( NULL, hResInfo )`
- [L1225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1225) **if_statement** `if( NULL == ( hResData = LoadResource( NULL, hResInfo ) ) )`
- [L1226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1226) **call_expression** `DXTRACE_ERR( TEXT("<string>"), E_FAIL )`
- [L1226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1226) **call_expression** `TEXT("<string>")`
- [L1226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1226) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), E_FAIL );`
- [L1228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1228) **assignment_expression** `dwSize = SizeofResource( NULL, hResInfo )`
- [L1228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1228) **binary_expression** `0 == ( dwSize = SizeofResource( NULL, hResInfo ) )`
- [L1228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1228) **call_expression** `SizeofResource( NULL, hResInfo )`
- [L1228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1228) **if_statement** `if( 0 == ( dwSize = SizeofResource( NULL, hResInfo ) ) )`
- [L1229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1229) **call_expression** `DXTRACE_ERR( TEXT("<string>"), E_FAIL )`
- [L1229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1229) **call_expression** `TEXT("<string>")`
- [L1229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1229) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), E_FAIL );`
- [L1231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1231) **assignment_expression** `pvRes = LockResource( hResData )`
- [L1231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1231) **binary_expression** `NULL == ( pvRes = LockResource( hResData ) )`
- [L1231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1231) **call_expression** `LockResource( hResData )`
- [L1231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1231) **if_statement** `if( NULL == ( pvRes = LockResource( hResData ) ) )`
- [L1232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1232) **call_expression** `DXTRACE_ERR( TEXT("<string>"), E_FAIL )`
- [L1232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1232) **call_expression** `TEXT("<string>")`
- [L1232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1232) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), E_FAIL );`
- [L1234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1234) **assignment_expression** `m_pResourceBuffer = new CHAR[ dwSize ]`
- [L1234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1234) **new_expression** `new CHAR[ dwSize ]`
- [L1235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1235) **call_expression** `memcpy( m_pResourceBuffer, pvRes, dwSize )`
- [L1238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1238) **call_expression** `SecureZeroMemory( &mmioInfo, sizeof(mmioInfo) )`
- [L1238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1238) **sizeof_expression** `sizeof(mmioInfo)`
- [L1239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1239) **assignment_expression** `mmioInfo.fccIOProc = FOURCC_MEM`
- [L1240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1240) **assignment_expression** `mmioInfo.cchBuffer = dwSize`
- [L1241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1241) **assignment_expression** `mmioInfo.pchBuffer = (CHAR*) m_pResourceBuffer`
- [L1241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1241) **cast_expression** `(CHAR*) m_pResourceBuffer`
- [L1243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1243) **assignment_expression** `m_hmmio = mmioOpen( NULL, &mmioInfo, MMIO_ALLOCBUF \| MMIO_READ )`
- [L1243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1243) **binary_expression** `MMIO_ALLOCBUF \| MMIO_READ`
- [L1243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1243) **call_expression** `mmioOpen( NULL, &mmioInfo, MMIO_ALLOCBUF \| MMIO_READ )`
- [L1246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1246) **assignment_expression** `hr = ReadMMIO()`
- [L1246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1246) **call_expression** `FAILED( hr = ReadMMIO() )`
- [L1246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1246) **call_expression** `ReadMMIO()`
- [L1246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1246) **if_statement** `if( FAILED( hr = ReadMMIO() ) )`
- [L1249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1249) **call_expression** `mmioClose( m_hmmio, 0 )`
- [L1250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1250) **call_expression** `DXTRACE_ERR( TEXT("<string>"), hr )`
- [L1250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1250) **call_expression** `TEXT("<string>")`
- [L1250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1250) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), hr );`
- [L1253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1253) **assignment_expression** `hr = ResetFile()`
- [L1253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1253) **call_expression** `FAILED( hr = ResetFile() )`
- [L1253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1253) **call_expression** `ResetFile()`
- [L1253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1253) **if_statement** `if( FAILED( hr = ResetFile() ) )`
- [L1254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1254) **call_expression** `DXTRACE_ERR( TEXT("<string>"), hr )`
- [L1254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1254) **call_expression** `TEXT("<string>")`
- [L1254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1254) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), hr );`
- [L1257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1257) **assignment_expression** `m_dwSize = m_ck.cksize`
- [L1261–1262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1261-L1262) **binary_expression** `MMIO_ALLOCBUF \| MMIO_READWRITE`
- [L1261–1263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1261-L1263) **assignment_expression** `m_hmmio = mmioOpen( strFileName, NULL, MMIO_ALLOCBUF \| MMIO_READWRITE \| MMIO_CREATE )`
- [L1261–1263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1261-L1263) **binary_expression** `MMIO_ALLOCBUF \| MMIO_READWRITE \| MMIO_CREATE`
- [L1261–1263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1261-L1263) **call_expression** `mmioOpen( strFileName, NULL, MMIO_ALLOCBUF \| MMIO_READWRITE \| MMIO_CREATE )`
- [L1264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1264) **binary_expression** `NULL == m_hmmio`
- [L1264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1264) **if_statement** `if( NULL == m_hmmio )`
- [L1265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1265) **call_expression** `DXTRACE_ERR( TEXT("<string>"), E_FAIL )`
- [L1265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1265) **call_expression** `TEXT("<string>")`
- [L1265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1265) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), E_FAIL );`
- [L1267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1267) **assignment_expression** `hr = WriteMMIO( pwfx )`
- [L1267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1267) **call_expression** `FAILED( hr = WriteMMIO( pwfx ) )`
- [L1267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1267) **call_expression** `WriteMMIO( pwfx )`
- [L1267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1267) **if_statement** `if( FAILED( hr = WriteMMIO( pwfx ) ) )`
- [L1269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1269) **call_expression** `mmioClose( m_hmmio, 0 )`
- [L1270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1270) **call_expression** `DXTRACE_ERR( TEXT("<string>"), hr )`
- [L1270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1270) **call_expression** `TEXT("<string>")`
- [L1270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1270) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), hr );`
- [L1273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1273) **assignment_expression** `hr = ResetFile()`
- [L1273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1273) **call_expression** `FAILED( hr = ResetFile() )`
- [L1273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1273) **call_expression** `ResetFile()`
- [L1273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1273) **if_statement** `if( FAILED( hr = ResetFile() ) )`
- [L1274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1274) **call_expression** `DXTRACE_ERR( TEXT("<string>"), hr )`
- [L1274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1274) **call_expression** `TEXT("<string>")`
- [L1274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1274) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), hr );`
- [L1277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1277) **return_statement** `return hr;`


### CWaveFile::OpenFromMemory — [L1287–1300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1287-L1300)

`HRESULT CWaveFile::OpenFromMemory( BYTE* pbData, ULONG ulDataSize, WAVEFORMATEX* pwfx, DWORD dwFlags )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1290) **assignment_expression** `m_pwfx = pwfx`
- [L1291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1291) **assignment_expression** `m_ulDataSize = ulDataSize`
- [L1292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1292) **assignment_expression** `m_pbData = pbData`
- [L1293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1293) **assignment_expression** `m_pbDataCur = m_pbData`
- [L1294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1294) **assignment_expression** `m_bIsReadingFromMemory = TRUE`
- [L1296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1296) **binary_expression** `dwFlags != WAVEFILE_READ`
- [L1296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1296) **if_statement** `if( dwFlags != WAVEFILE_READ )`
- [L1297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1297) **return_statement** `return E_NOTIMPL;`
- [L1299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1299) **return_statement** `return S_OK;`


### CWaveFile::ReadMMIO — [L1311–1385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1311-L1385)

`HRESULT CWaveFile::ReadMMIO()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1316) **assignment_expression** `m_pwfx = NULL`
- [L1318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1318) **binary_expression** `0 != mmioDescend( m_hmmio, &m_ckRiff, NULL, 0 )`
- [L1318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1318) **call_expression** `mmioDescend( m_hmmio, &m_ckRiff, NULL, 0 )`
- [L1318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1318) **if_statement** `if( ( 0 != mmioDescend( m_hmmio, &m_ckRiff, NULL, 0 ) ) )`
- [L1319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1319) **call_expression** `DXTRACE_ERR( TEXT("<string>"), E_FAIL )`
- [L1319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1319) **call_expression** `TEXT("<string>")`
- [L1319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1319) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), E_FAIL );`
- [L1322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1322) **binary_expression** `m_ckRiff.ckid != FOURCC_RIFF`
- [L1322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1322) **if_statement** `if( (m_ckRiff.ckid != FOURCC_RIFF) \|\| (m_ckRiff.fccType != mmioFOURCC("<string>", "<string>", "<string>", "<string>") ) )`
- [L1322–1323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1322-L1323) **binary_expression** `(m_ckRiff.ckid != FOURCC_RIFF) \|\| (m_ckRiff.fccType != mmioFOURCC("<string>", "<string>", "<string>", "<string>") )`
- [L1323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1323) **binary_expression** `m_ckRiff.fccType != mmioFOURCC("<string>", "<string>", "<string>", "<string>")`
- [L1323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1323) **call_expression** `mmioFOURCC("<string>", "<string>", "<string>", "<string>")`
- [L1324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1324) **call_expression** `DXTRACE_ERR( TEXT("<string>"), E_FAIL )`
- [L1324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1324) **call_expression** `TEXT("<string>")`
- [L1324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1324) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), E_FAIL );`
- [L1327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1327) **assignment_expression** `ckIn.ckid = mmioFOURCC("<string>", "<string>", "<string>", "<string>")`
- [L1327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1327) **call_expression** `mmioFOURCC("<string>", "<string>", "<string>", "<string>")`
- [L1328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1328) **binary_expression** `0 != mmioDescend( m_hmmio, &ckIn, &m_ckRiff, MMIO_FINDCHUNK )`
- [L1328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1328) **call_expression** `mmioDescend( m_hmmio, &ckIn, &m_ckRiff, MMIO_FINDCHUNK )`
- [L1328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1328) **if_statement** `if( 0 != mmioDescend( m_hmmio, &ckIn, &m_ckRiff, MMIO_FINDCHUNK ) )`
- [L1329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1329) **call_expression** `DXTRACE_ERR( TEXT("<string>"), E_FAIL )`
- [L1329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1329) **call_expression** `TEXT("<string>")`
- [L1329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1329) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), E_FAIL );`
- [L1333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1333) **binary_expression** `ckIn.cksize < (LONG) sizeof(PCMWAVEFORMAT)`
- [L1333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1333) **cast_expression** `(LONG) sizeof(PCMWAVEFORMAT)`
- [L1333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1333) **if_statement** `if( ckIn.cksize < (LONG) sizeof(PCMWAVEFORMAT) )`
- [L1333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1333) **sizeof_expression** `sizeof(PCMWAVEFORMAT)`
- [L1334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1334) **call_expression** `DXTRACE_ERR( TEXT("<string>"), E_FAIL )`
- [L1334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1334) **call_expression** `TEXT("<string>")`
- [L1334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1334) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), E_FAIL );`
- [L1337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1337) **binary_expression** `(HPSTR) &pcmWaveFormat`
- [L1337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1337) **if_statement** `if( mmioRead( m_hmmio, (HPSTR) &pcmWaveFormat, sizeof(pcmWaveFormat)) != sizeof(pcmWaveFormat) )`
- [L1337–1338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1337-L1338) **binary_expression** `mmioRead( m_hmmio, (HPSTR) &pcmWaveFormat, sizeof(pcmWaveFormat)) != sizeof(pcmWaveFormat)`
- [L1337–1338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1337-L1338) **call_expression** `mmioRead( m_hmmio, (HPSTR) &pcmWaveFormat, sizeof(pcmWaveFormat))`
- [L1338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1338) **sizeof_expression** `sizeof(pcmWaveFormat)`
- [L1339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1339) **call_expression** `DXTRACE_ERR( TEXT("<string>"), E_FAIL )`
- [L1339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1339) **call_expression** `TEXT("<string>")`
- [L1339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1339) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), E_FAIL );`
- [L1343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1343) **binary_expression** `pcmWaveFormat.wf.wFormatTag == WAVE_FORMAT_PCM`
- [L1343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1343) **if_statement** `if( pcmWaveFormat.wf.wFormatTag == WAVE_FORMAT_PCM )`
- [L1345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1345) **assignment_expression** `m_pwfx = (WAVEFORMATEX*)new CHAR[ sizeof(WAVEFORMATEX) ]`
- [L1345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1345) **cast_expression** `(WAVEFORMATEX*)new CHAR[ sizeof(WAVEFORMATEX) ]`
- [L1345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1345) **new_expression** `new CHAR[ sizeof(WAVEFORMATEX) ]`
- [L1345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1345) **sizeof_expression** `sizeof(WAVEFORMATEX)`
- [L1346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1346) **binary_expression** `NULL == m_pwfx`
- [L1346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1346) **if_statement** `if( NULL == m_pwfx )`
- [L1347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1347) **call_expression** `DXTRACE_ERR( TEXT("<string>"), E_FAIL )`
- [L1347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1347) **call_expression** `TEXT("<string>")`
- [L1347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1347) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), E_FAIL );`
- [L1350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1350) **call_expression** `memcpy( m_pwfx, &pcmWaveFormat, sizeof(pcmWaveFormat) )`
- [L1350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1350) **sizeof_expression** `sizeof(pcmWaveFormat)`
- [L1351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1351) **assignment_expression** `m_pwfx->cbSize = 0`
- [L1356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1356) **init_declarator** `cbExtraBytes = 0L`
- [L1357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1357) **binary_expression** `mmioRead( m_hmmio, (CHAR*)&cbExtraBytes, sizeof(WORD)) != sizeof(WORD)`
- [L1357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1357) **call_expression** `mmioRead( m_hmmio, (CHAR*)&cbExtraBytes, sizeof(WORD))`
- [L1357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1357) **cast_expression** `(CHAR*)&cbExtraBytes`
- [L1357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1357) **if_statement** `if( mmioRead( m_hmmio, (CHAR*)&cbExtraBytes, sizeof(WORD)) != sizeof(WORD) )`
- [L1357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1357) **sizeof_expression** `sizeof(WORD)`
- [L1358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1358) **call_expression** `DXTRACE_ERR( TEXT("<string>"), E_FAIL )`
- [L1358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1358) **call_expression** `TEXT("<string>")`
- [L1358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1358) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), E_FAIL );`
- [L1360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1360) **assignment_expression** `m_pwfx = (WAVEFORMATEX*)new CHAR[ sizeof(WAVEFORMATEX) + cbExtraBytes ]`
- [L1360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1360) **binary_expression** `sizeof(WAVEFORMATEX) + cbExtraBytes`
- [L1360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1360) **cast_expression** `(WAVEFORMATEX*)new CHAR[ sizeof(WAVEFORMATEX) + cbExtraBytes ]`
- [L1360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1360) **new_expression** `new CHAR[ sizeof(WAVEFORMATEX) + cbExtraBytes ]`
- [L1360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1360) **sizeof_expression** `sizeof(WAVEFORMATEX)`
- [L1361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1361) **binary_expression** `NULL == m_pwfx`
- [L1361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1361) **if_statement** `if( NULL == m_pwfx )`
- [L1362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1362) **call_expression** `DXTRACE_ERR( TEXT("<string>"), E_FAIL )`
- [L1362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1362) **call_expression** `TEXT("<string>")`
- [L1362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1362) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), E_FAIL );`
- [L1365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1365) **call_expression** `memcpy( m_pwfx, &pcmWaveFormat, sizeof(pcmWaveFormat) )`
- [L1365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1365) **sizeof_expression** `sizeof(pcmWaveFormat)`
- [L1366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1366) **assignment_expression** `m_pwfx->cbSize = cbExtraBytes`
- [L1369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1369) **binary_expression** `((BYTE*)&(m_pwfx->cbSize))+sizeof(WORD)`
- [L1369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1369) **cast_expression** `(BYTE*)&(m_pwfx->cbSize)`
- [L1369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1369) **cast_expression** `(CHAR*)(((BYTE*)&(m_pwfx->cbSize))+sizeof(WORD))`
- [L1369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1369) **if_statement** `if( mmioRead( m_hmmio, (CHAR*)(((BYTE*)&(m_pwfx->cbSize))+sizeof(WORD)), cbExtraBytes ) != cbExtraBytes )`
- [L1369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1369) **sizeof_expression** `sizeof(WORD)`
- [L1369–1370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1369-L1370) **binary_expression** `mmioRead( m_hmmio, (CHAR*)(((BYTE*)&(m_pwfx->cbSize))+sizeof(WORD)), cbExtraBytes ) != cbExtraBytes`
- [L1369–1370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1369-L1370) **call_expression** `mmioRead( m_hmmio, (CHAR*)(((BYTE*)&(m_pwfx->cbSize))+sizeof(WORD)), cbExtraBytes )`
- [L1372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1372) **call_expression** `SAFE_DELETE( m_pwfx )`
- [L1373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1373) **call_expression** `DXTRACE_ERR( TEXT("<string>"), E_FAIL )`
- [L1373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1373) **call_expression** `TEXT("<string>")`
- [L1373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1373) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), E_FAIL );`
- [L1378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1378) **binary_expression** `0 != mmioAscend( m_hmmio, &ckIn, 0 )`
- [L1378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1378) **call_expression** `mmioAscend( m_hmmio, &ckIn, 0 )`
- [L1378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1378) **if_statement** `if( 0 != mmioAscend( m_hmmio, &ckIn, 0 ) )`
- [L1380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1380) **call_expression** `SAFE_DELETE( m_pwfx )`
- [L1381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1381) **call_expression** `DXTRACE_ERR( TEXT("<string>"), E_FAIL )`
- [L1381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1381) **call_expression** `TEXT("<string>")`
- [L1381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1381) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), E_FAIL );`
- [L1384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1384) **return_statement** `return S_OK;`


### CWaveFile::GetSize — [L1394–1397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1394-L1397)

`DWORD CWaveFile::GetSize()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1396) **return_statement** `return m_dwSize;`


### CWaveFile::ResetFile — [L1407–1445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1407-L1445)

`HRESULT CWaveFile::ResetFile()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1409) **if_statement** `if( m_bIsReadingFromMemory )`
- [L1411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1411) **assignment_expression** `m_pbDataCur = m_pbData`
- [L1415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1415) **binary_expression** `m_hmmio == NULL`
- [L1415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1415) **if_statement** `if( m_hmmio == NULL )`
- [L1416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1416) **return_statement** `return CO_E_NOTINITIALIZED;`
- [L1418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1418) **binary_expression** `m_dwFlags == WAVEFILE_READ`
- [L1418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1418) **if_statement** `if( m_dwFlags == WAVEFILE_READ )`
- [L1421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1421) **binary_expression** `m_ckRiff.dwDataOffset + sizeof(FOURCC)`
- [L1421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1421) **if_statement** `if( -1 == mmioSeek( m_hmmio, m_ckRiff.dwDataOffset + sizeof(FOURCC), SEEK_SET ) )`
- [L1421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1421) **sizeof_expression** `sizeof(FOURCC)`
- [L1421–1422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1421-L1422) **binary_expression** `-1 == mmioSeek( m_hmmio, m_ckRiff.dwDataOffset + sizeof(FOURCC), SEEK_SET )`
- [L1421–1422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1421-L1422) **call_expression** `mmioSeek( m_hmmio, m_ckRiff.dwDataOffset + sizeof(FOURCC), SEEK_SET )`
- [L1423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1423) **call_expression** `DXTRACE_ERR( TEXT("<string>"), E_FAIL )`
- [L1423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1423) **call_expression** `TEXT("<string>")`
- [L1423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1423) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), E_FAIL );`
- [L1426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1426) **assignment_expression** `m_ck.ckid = mmioFOURCC("<string>", "<string>", "<string>", "<string>")`
- [L1426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1426) **call_expression** `mmioFOURCC("<string>", "<string>", "<string>", "<string>")`
- [L1427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1427) **binary_expression** `0 != mmioDescend( m_hmmio, &m_ck, &m_ckRiff, MMIO_FINDCHUNK )`
- [L1427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1427) **call_expression** `mmioDescend( m_hmmio, &m_ck, &m_ckRiff, MMIO_FINDCHUNK )`
- [L1427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1427) **if_statement** `if( 0 != mmioDescend( m_hmmio, &m_ck, &m_ckRiff, MMIO_FINDCHUNK ) )`
- [L1428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1428) **call_expression** `DXTRACE_ERR( TEXT("<string>"), E_FAIL )`
- [L1428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1428) **call_expression** `TEXT("<string>")`
- [L1428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1428) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), E_FAIL );`
- [L1433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1433) **assignment_expression** `m_ck.ckid = mmioFOURCC("<string>", "<string>", "<string>", "<string>")`
- [L1433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1433) **call_expression** `mmioFOURCC("<string>", "<string>", "<string>", "<string>")`
- [L1434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1434) **assignment_expression** `m_ck.cksize = 0`
- [L1436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1436) **binary_expression** `0 != mmioCreateChunk( m_hmmio, &m_ck, 0 )`
- [L1436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1436) **call_expression** `mmioCreateChunk( m_hmmio, &m_ck, 0 )`
- [L1436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1436) **if_statement** `if( 0 != mmioCreateChunk( m_hmmio, &m_ck, 0 ) )`
- [L1437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1437) **call_expression** `DXTRACE_ERR( TEXT("<string>"), E_FAIL )`
- [L1437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1437) **call_expression** `TEXT("<string>")`
- [L1437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1437) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), E_FAIL );`
- [L1439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1439) **binary_expression** `0 != mmioGetInfo( m_hmmio, &m_mmioinfoOut, 0 )`
- [L1439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1439) **call_expression** `mmioGetInfo( m_hmmio, &m_mmioinfoOut, 0 )`
- [L1439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1439) **if_statement** `if( 0 != mmioGetInfo( m_hmmio, &m_mmioinfoOut, 0 ) )`
- [L1440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1440) **call_expression** `DXTRACE_ERR( TEXT("<string>"), E_FAIL )`
- [L1440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1440) **call_expression** `TEXT("<string>")`
- [L1440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1440) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), E_FAIL );`
- [L1444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1444) **return_statement** `return S_OK;`


### CWaveFile::Read — [L1458–1526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1458-L1526)

`HRESULT CWaveFile::Read( BYTE* pBuffer, DWORD dwSizeToRead, DWORD* pdwSizeRead )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1460) **if_statement** `if( m_bIsReadingFromMemory )`
- [L1462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1462) **binary_expression** `m_pbDataCur == NULL`
- [L1462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1462) **if_statement** `if( m_pbDataCur == NULL )`
- [L1463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1463) **return_statement** `return CO_E_NOTINITIALIZED;`
- [L1464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1464) **binary_expression** `pdwSizeRead != NULL`
- [L1464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1464) **if_statement** `if( pdwSizeRead != NULL )`
- [L1465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1465) **assignment_expression** `*pdwSizeRead = 0`
- [L1467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1467) **binary_expression** `m_pbDataCur + dwSizeToRead`
- [L1467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1467) **cast_expression** `(BYTE*)(m_pbDataCur + dwSizeToRead)`
- [L1467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1467) **if_statement** `if( (BYTE*)(m_pbDataCur + dwSizeToRead) > (BYTE*)(m_pbData + m_ulDataSize) )`
- [L1467–1468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1467-L1468) **binary_expression** `(BYTE*)(m_pbDataCur + dwSizeToRead) > (BYTE*)(m_pbData + m_ulDataSize)`
- [L1468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1468) **binary_expression** `m_pbData + m_ulDataSize`
- [L1468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1468) **cast_expression** `(BYTE*)(m_pbData + m_ulDataSize)`
- [L1470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1470) **assignment_expression** `dwSizeToRead = m_ulDataSize - (DWORD)(m_pbDataCur - m_pbData)`
- [L1470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1470) **binary_expression** `m_pbDataCur - m_pbData`
- [L1470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1470) **binary_expression** `m_ulDataSize - (DWORD)(m_pbDataCur - m_pbData)`
- [L1470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1470) **call_expression** `(DWORD)(m_pbDataCur - m_pbData)`
- [L1473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1473) **call_expression** `CopyMemory( pBuffer, m_pbDataCur, dwSizeToRead )`
- [L1475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1475) **binary_expression** `pdwSizeRead != NULL`
- [L1475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1475) **if_statement** `if( pdwSizeRead != NULL )`
- [L1476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1476) **assignment_expression** `*pdwSizeRead = dwSizeToRead`
- [L1478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1478) **return_statement** `return S_OK;`
- [L1484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1484) **binary_expression** `m_hmmio == NULL`
- [L1484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1484) **if_statement** `if( m_hmmio == NULL )`
- [L1485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1485) **return_statement** `return CO_E_NOTINITIALIZED;`
- [L1486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1486) **binary_expression** `pBuffer == NULL`
- [L1486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1486) **binary_expression** `pBuffer == NULL \|\| pdwSizeRead == NULL`
- [L1486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1486) **binary_expression** `pdwSizeRead == NULL`
- [L1486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1486) **if_statement** `if( pBuffer == NULL \|\| pdwSizeRead == NULL )`
- [L1487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1487) **return_statement** `return E_INVALIDARG;`
- [L1489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1489) **binary_expression** `pdwSizeRead != NULL`
- [L1489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1489) **if_statement** `if( pdwSizeRead != NULL )`
- [L1490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1490) **assignment_expression** `*pdwSizeRead = 0`
- [L1492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1492) **binary_expression** `0 != mmioGetInfo( m_hmmio, &mmioinfoIn, 0 )`
- [L1492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1492) **call_expression** `mmioGetInfo( m_hmmio, &mmioinfoIn, 0 )`
- [L1492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1492) **if_statement** `if( 0 != mmioGetInfo( m_hmmio, &mmioinfoIn, 0 ) )`
- [L1493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1493) **call_expression** `DXTRACE_ERR( TEXT("<string>"), E_FAIL )`
- [L1493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1493) **call_expression** `TEXT("<string>")`
- [L1493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1493) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), E_FAIL );`
- [L1495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1495) **init_declarator** `cbDataIn = dwSizeToRead`
- [L1496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1496) **binary_expression** `cbDataIn > m_ck.cksize`
- [L1496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1496) **if_statement** `if( cbDataIn > m_ck.cksize )`
- [L1497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1497) **assignment_expression** `cbDataIn = m_ck.cksize`
- [L1499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1499) **assignment_expression** `m_ck.cksize -= cbDataIn`
- [L1501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1501) **binary_expression** `cT < cbDataIn`
- [L1501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1501) **for_statement** `for( DWORD cT = 0; cT < cbDataIn; cT++ )`
- [L1501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1501) **init_declarator** `cT = 0`
- [L1501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1501) **update_expression** `cT++`
- [L1504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1504) **binary_expression** `mmioinfoIn.pchNext == mmioinfoIn.pchEndRead`
- [L1504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1504) **if_statement** `if( mmioinfoIn.pchNext == mmioinfoIn.pchEndRead )`
- [L1506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1506) **binary_expression** `0 != mmioAdvance( m_hmmio, &mmioinfoIn, MMIO_READ )`
- [L1506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1506) **call_expression** `mmioAdvance( m_hmmio, &mmioinfoIn, MMIO_READ )`
- [L1506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1506) **if_statement** `if( 0 != mmioAdvance( m_hmmio, &mmioinfoIn, MMIO_READ ) )`
- [L1507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1507) **call_expression** `DXTRACE_ERR( TEXT("<string>"), E_FAIL )`
- [L1507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1507) **call_expression** `TEXT("<string>")`
- [L1507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1507) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), E_FAIL );`
- [L1509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1509) **binary_expression** `mmioinfoIn.pchNext == mmioinfoIn.pchEndRead`
- [L1509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1509) **if_statement** `if( mmioinfoIn.pchNext == mmioinfoIn.pchEndRead )`
- [L1510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1510) **call_expression** `DXTRACE_ERR( TEXT("<string>"), E_FAIL )`
- [L1510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1510) **call_expression** `TEXT("<string>")`
- [L1510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1510) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), E_FAIL );`
- [L1514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1514) **assignment_expression** `*((BYTE*)pBuffer+cT) = *((BYTE*)mmioinfoIn.pchNext)`
- [L1514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1514) **binary_expression** `(BYTE*)pBuffer+cT`
- [L1514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1514) **cast_expression** `(BYTE*)mmioinfoIn.pchNext`
- [L1514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1514) **cast_expression** `(BYTE*)pBuffer`
- [L1515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1515) **update_expression** `mmioinfoIn.pchNext++`
- [L1518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1518) **binary_expression** `0 != mmioSetInfo( m_hmmio, &mmioinfoIn, 0 )`
- [L1518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1518) **call_expression** `mmioSetInfo( m_hmmio, &mmioinfoIn, 0 )`
- [L1518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1518) **if_statement** `if( 0 != mmioSetInfo( m_hmmio, &mmioinfoIn, 0 ) )`
- [L1519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1519) **call_expression** `DXTRACE_ERR( TEXT("<string>"), E_FAIL )`
- [L1519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1519) **call_expression** `TEXT("<string>")`
- [L1519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1519) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), E_FAIL );`
- [L1521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1521) **binary_expression** `pdwSizeRead != NULL`
- [L1521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1521) **if_statement** `if( pdwSizeRead != NULL )`
- [L1522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1522) **assignment_expression** `*pdwSizeRead = cbDataIn`
- [L1524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1524) **return_statement** `return S_OK;`


### CWaveFile::Close — [L1535–1586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1535-L1586)

`HRESULT CWaveFile::Close()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1537) **binary_expression** `m_dwFlags == WAVEFILE_READ`
- [L1537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1537) **if_statement** `if( m_dwFlags == WAVEFILE_READ )`
- [L1539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1539) **call_expression** `mmioClose( m_hmmio, 0 )`
- [L1540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1540) **assignment_expression** `m_hmmio = NULL`
- [L1541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1541) **call_expression** `SAFE_DELETE_ARRAY( m_pResourceBuffer )`
- [L1545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1545) **assignment_expression** `m_mmioinfoOut.dwFlags \|= MMIO_DIRTY`
- [L1547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1547) **binary_expression** `m_hmmio == NULL`
- [L1547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1547) **if_statement** `if( m_hmmio == NULL )`
- [L1548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1548) **return_statement** `return CO_E_NOTINITIALIZED;`
- [L1550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1550) **binary_expression** `0 != mmioSetInfo( m_hmmio, &m_mmioinfoOut, 0 )`
- [L1550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1550) **call_expression** `mmioSetInfo( m_hmmio, &m_mmioinfoOut, 0 )`
- [L1550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1550) **if_statement** `if( 0 != mmioSetInfo( m_hmmio, &m_mmioinfoOut, 0 ) )`
- [L1551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1551) **call_expression** `DXTRACE_ERR( TEXT("<string>"), E_FAIL )`
- [L1551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1551) **call_expression** `TEXT("<string>")`
- [L1551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1551) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), E_FAIL );`
- [L1555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1555) **binary_expression** `0 != mmioAscend( m_hmmio, &m_ck, 0 )`
- [L1555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1555) **call_expression** `mmioAscend( m_hmmio, &m_ck, 0 )`
- [L1555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1555) **if_statement** `if( 0 != mmioAscend( m_hmmio, &m_ck, 0 ) )`
- [L1556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1556) **call_expression** `DXTRACE_ERR( TEXT("<string>"), E_FAIL )`
- [L1556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1556) **call_expression** `TEXT("<string>")`
- [L1556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1556) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), E_FAIL );`
- [L1559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1559) **binary_expression** `0 != mmioAscend( m_hmmio, &m_ckRiff, 0 )`
- [L1559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1559) **call_expression** `mmioAscend( m_hmmio, &m_ckRiff, 0 )`
- [L1559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1559) **if_statement** `if( 0 != mmioAscend( m_hmmio, &m_ckRiff, 0 ) )`
- [L1560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1560) **call_expression** `DXTRACE_ERR( TEXT("<string>"), E_FAIL )`
- [L1560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1560) **call_expression** `TEXT("<string>")`
- [L1560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1560) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), E_FAIL );`
- [L1562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1562) **call_expression** `mmioSeek( m_hmmio, 0, SEEK_SET )`
- [L1564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1564) **binary_expression** `0 != (INT)mmioDescend( m_hmmio, &m_ckRiff, NULL, 0 )`
- [L1564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1564) **call_expression** `mmioDescend( m_hmmio, &m_ckRiff, NULL, 0 )`
- [L1564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1564) **cast_expression** `(INT)mmioDescend( m_hmmio, &m_ckRiff, NULL, 0 )`
- [L1564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1564) **if_statement** `if( 0 != (INT)mmioDescend( m_hmmio, &m_ckRiff, NULL, 0 ) )`
- [L1565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1565) **call_expression** `DXTRACE_ERR( TEXT("<string>"), E_FAIL )`
- [L1565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1565) **call_expression** `TEXT("<string>")`
- [L1565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1565) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), E_FAIL );`
- [L1567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1567) **assignment_expression** `m_ck.ckid = mmioFOURCC("<string>", "<string>", "<string>", "<string>")`
- [L1567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1567) **call_expression** `mmioFOURCC("<string>", "<string>", "<string>", "<string>")`
- [L1569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1569) **binary_expression** `0 == mmioDescend( m_hmmio, &m_ck, &m_ckRiff, MMIO_FINDCHUNK )`
- [L1569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1569) **call_expression** `mmioDescend( m_hmmio, &m_ck, &m_ckRiff, MMIO_FINDCHUNK )`
- [L1569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1569) **if_statement** `if( 0 == mmioDescend( m_hmmio, &m_ck, &m_ckRiff, MMIO_FINDCHUNK ) )`
- [L1571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1571) **init_declarator** `dwSamples = 0`
- [L1572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1572) **binary_expression** `(HPSTR)&dwSamples`
- [L1572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1572) **call_expression** `mmioWrite( m_hmmio, (HPSTR)&dwSamples, sizeof(DWORD) )`
- [L1572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1572) **sizeof_expression** `sizeof(DWORD)`
- [L1573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1573) **call_expression** `mmioAscend( m_hmmio, &m_ck, 0 )`
- [L1578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1578) **binary_expression** `0 != mmioAscend( m_hmmio, &m_ckRiff, 0 )`
- [L1578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1578) **call_expression** `mmioAscend( m_hmmio, &m_ckRiff, 0 )`
- [L1578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1578) **if_statement** `if( 0 != mmioAscend( m_hmmio, &m_ckRiff, 0 ) )`
- [L1579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1579) **call_expression** `DXTRACE_ERR( TEXT("<string>"), E_FAIL )`
- [L1579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1579) **call_expression** `TEXT("<string>")`
- [L1579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1579) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), E_FAIL );`
- [L1581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1581) **call_expression** `mmioClose( m_hmmio, 0 )`
- [L1582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1582) **assignment_expression** `m_hmmio = NULL`
- [L1585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1585) **return_statement** `return S_OK;`


### CWaveFile::WriteMMIO — [L1598–1659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1598-L1659)

`HRESULT CWaveFile::WriteMMIO( WAVEFORMATEX *pwfxDest )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1603) **assignment_expression** `dwFactChunk = (DWORD)-1`
- [L1603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1603) **binary_expression** `(DWORD)-1`
- [L1606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1606) **assignment_expression** `m_ckRiff.fccType = mmioFOURCC("<string>", "<string>", "<string>", "<string>")`
- [L1606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1606) **call_expression** `mmioFOURCC("<string>", "<string>", "<string>", "<string>")`
- [L1607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1607) **assignment_expression** `m_ckRiff.cksize = 0`
- [L1609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1609) **binary_expression** `0 != mmioCreateChunk( m_hmmio, &m_ckRiff, MMIO_CREATERIFF )`
- [L1609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1609) **call_expression** `mmioCreateChunk( m_hmmio, &m_ckRiff, MMIO_CREATERIFF )`
- [L1609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1609) **if_statement** `if( 0 != mmioCreateChunk( m_hmmio, &m_ckRiff, MMIO_CREATERIFF ) )`
- [L1610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1610) **call_expression** `DXTRACE_ERR( TEXT("<string>"), E_FAIL )`
- [L1610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1610) **call_expression** `TEXT("<string>")`
- [L1610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1610) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), E_FAIL );`
- [L1616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1616) **assignment_expression** `m_ck.ckid = mmioFOURCC("<string>", "<string>", "<string>", "<string>")`
- [L1616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1616) **call_expression** `mmioFOURCC("<string>", "<string>", "<string>", "<string>")`
- [L1617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1617) **assignment_expression** `m_ck.cksize = sizeof(PCMWAVEFORMAT)`
- [L1617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1617) **sizeof_expression** `sizeof(PCMWAVEFORMAT)`
- [L1619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1619) **binary_expression** `0 != mmioCreateChunk( m_hmmio, &m_ck, 0 )`
- [L1619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1619) **call_expression** `mmioCreateChunk( m_hmmio, &m_ck, 0 )`
- [L1619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1619) **if_statement** `if( 0 != mmioCreateChunk( m_hmmio, &m_ck, 0 ) )`
- [L1620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1620) **call_expression** `DXTRACE_ERR( TEXT("<string>"), E_FAIL )`
- [L1620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1620) **call_expression** `TEXT("<string>")`
- [L1620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1620) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), E_FAIL );`
- [L1623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1623) **binary_expression** `pwfxDest->wFormatTag == WAVE_FORMAT_PCM`
- [L1623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1623) **if_statement** `if( pwfxDest->wFormatTag == WAVE_FORMAT_PCM )`
- [L1625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1625) **cast_expression** `(HPSTR) pwfxDest`
- [L1625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1625) **if_statement** `if( mmioWrite( m_hmmio, (HPSTR) pwfxDest, sizeof(PCMWAVEFORMAT)) != sizeof(PCMWAVEFORMAT))`
- [L1625–1626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1625-L1626) **binary_expression** `mmioWrite( m_hmmio, (HPSTR) pwfxDest, sizeof(PCMWAVEFORMAT)) != sizeof(PCMWAVEFORMAT)`
- [L1625–1626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1625-L1626) **call_expression** `mmioWrite( m_hmmio, (HPSTR) pwfxDest, sizeof(PCMWAVEFORMAT))`
- [L1626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1626) **sizeof_expression** `sizeof(PCMWAVEFORMAT)`
- [L1627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1627) **call_expression** `DXTRACE_ERR( TEXT("<string>"), E_FAIL )`
- [L1627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1627) **call_expression** `TEXT("<string>")`
- [L1627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1627) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), E_FAIL );`
- [L1632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1632) **cast_expression** `(HPSTR) pwfxDest`
- [L1632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1632) **if_statement** `if( (UINT)mmioWrite( m_hmmio, (HPSTR) pwfxDest, sizeof(*pwfxDest) + pwfxDest->cbSize ) != ( sizeof(*pwfxDest) + pwfxDest->cbSize ) )`
- [L1632–1633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1632-L1633) **call_expression** `mmioWrite( m_hmmio, (HPSTR) pwfxDest, sizeof(*pwfxDest) + pwfxDest->cbSize )`
- [L1632–1633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1632-L1633) **cast_expression** `(UINT)mmioWrite( m_hmmio, (HPSTR) pwfxDest, sizeof(*pwfxDest) + pwfxDest->cbSize )`
- [L1632–1634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1632-L1634) **binary_expression** `(UINT)mmioWrite( m_hmmio, (HPSTR) pwfxDest, sizeof(*pwfxDest) + pwfxDest->cbSize ) != ( sizeof(*pwfxDest) + pwfxDest->cbSize )`
- [L1633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1633) **binary_expression** `sizeof(*pwfxDest) + pwfxDest->cbSize`
- [L1633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1633) **sizeof_expression** `sizeof(*pwfxDest)`
- [L1634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1634) **binary_expression** `sizeof(*pwfxDest) + pwfxDest->cbSize`
- [L1634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1634) **sizeof_expression** `sizeof(*pwfxDest)`
- [L1635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1635) **call_expression** `DXTRACE_ERR( TEXT("<string>"), E_FAIL )`
- [L1635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1635) **call_expression** `TEXT("<string>")`
- [L1635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1635) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), E_FAIL );`
- [L1639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1639) **binary_expression** `0 != mmioAscend( m_hmmio, &m_ck, 0 )`
- [L1639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1639) **call_expression** `mmioAscend( m_hmmio, &m_ck, 0 )`
- [L1639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1639) **if_statement** `if( 0 != mmioAscend( m_hmmio, &m_ck, 0 ) )`
- [L1640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1640) **call_expression** `DXTRACE_ERR( TEXT("<string>"), E_FAIL )`
- [L1640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1640) **call_expression** `TEXT("<string>")`
- [L1640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1640) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), E_FAIL );`
- [L1644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1644) **assignment_expression** `ckOut1.ckid = mmioFOURCC("<string>", "<string>", "<string>", "<string>")`
- [L1644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1644) **call_expression** `mmioFOURCC("<string>", "<string>", "<string>", "<string>")`
- [L1645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1645) **assignment_expression** `ckOut1.cksize = 0`
- [L1647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1647) **binary_expression** `0 != mmioCreateChunk( m_hmmio, &ckOut1, 0 )`
- [L1647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1647) **call_expression** `mmioCreateChunk( m_hmmio, &ckOut1, 0 )`
- [L1647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1647) **if_statement** `if( 0 != mmioCreateChunk( m_hmmio, &ckOut1, 0 ) )`
- [L1648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1648) **call_expression** `DXTRACE_ERR( TEXT("<string>"), E_FAIL )`
- [L1648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1648) **call_expression** `TEXT("<string>")`
- [L1648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1648) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), E_FAIL );`
- [L1650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1650) **binary_expression** `(HPSTR)&dwFactChunk`
- [L1650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1650) **call_expression** `mmioWrite( m_hmmio, (HPSTR)&dwFactChunk, sizeof(dwFactChunk))`
- [L1650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1650) **if_statement** `if( mmioWrite( m_hmmio, (HPSTR)&dwFactChunk, sizeof(dwFactChunk)) != sizeof(dwFactChunk) )`
- [L1650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1650) **sizeof_expression** `sizeof(dwFactChunk)`
- [L1650–1651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1650-L1651) **binary_expression** `mmioWrite( m_hmmio, (HPSTR)&dwFactChunk, sizeof(dwFactChunk)) != sizeof(dwFactChunk)`
- [L1651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1651) **sizeof_expression** `sizeof(dwFactChunk)`
- [L1652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1652) **call_expression** `DXTRACE_ERR( TEXT("<string>"), E_FAIL )`
- [L1652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1652) **call_expression** `TEXT("<string>")`
- [L1652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1652) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), E_FAIL );`
- [L1655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1655) **binary_expression** `0 != mmioAscend( m_hmmio, &ckOut1, 0 )`
- [L1655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1655) **call_expression** `mmioAscend( m_hmmio, &ckOut1, 0 )`
- [L1655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1655) **if_statement** `if( 0 != mmioAscend( m_hmmio, &ckOut1, 0 ) )`
- [L1656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1656) **call_expression** `DXTRACE_ERR( TEXT("<string>"), E_FAIL )`
- [L1656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1656) **call_expression** `TEXT("<string>")`
- [L1656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1656) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), E_FAIL );`
- [L1658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1658) **return_statement** `return S_OK;`


### CWaveFile::Write — [L1668–1697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1668-L1697)

`HRESULT CWaveFile::Write( UINT nSizeToWrite, BYTE* pbSrcData, UINT* pnSizeWrote )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1672) **if_statement** `if( m_bIsReadingFromMemory )`
- [L1673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1673) **return_statement** `return E_NOTIMPL;`
- [L1674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1674) **binary_expression** `m_hmmio == NULL`
- [L1674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1674) **if_statement** `if( m_hmmio == NULL )`
- [L1675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1675) **return_statement** `return CO_E_NOTINITIALIZED;`
- [L1676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1676) **binary_expression** `pbSrcData == NULL`
- [L1676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1676) **binary_expression** `pnSizeWrote == NULL`
- [L1676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1676) **binary_expression** `pnSizeWrote == NULL \|\| pbSrcData == NULL`
- [L1676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1676) **if_statement** `if( pnSizeWrote == NULL \|\| pbSrcData == NULL )`
- [L1677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1677) **return_statement** `return E_INVALIDARG;`
- [L1679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1679) **assignment_expression** `*pnSizeWrote = 0`
- [L1681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1681) **assignment_expression** `cT = 0`
- [L1681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1681) **binary_expression** `cT < nSizeToWrite`
- [L1681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1681) **for_statement** `for( cT = 0; cT < nSizeToWrite; cT++ )`
- [L1681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1681) **update_expression** `cT++`
- [L1683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1683) **binary_expression** `m_mmioinfoOut.pchNext == m_mmioinfoOut.pchEndWrite`
- [L1683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1683) **if_statement** `if( m_mmioinfoOut.pchNext == m_mmioinfoOut.pchEndWrite )`
- [L1685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1685) **assignment_expression** `m_mmioinfoOut.dwFlags \|= MMIO_DIRTY`
- [L1686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1686) **binary_expression** `0 != mmioAdvance( m_hmmio, &m_mmioinfoOut, MMIO_WRITE )`
- [L1686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1686) **call_expression** `mmioAdvance( m_hmmio, &m_mmioinfoOut, MMIO_WRITE )`
- [L1686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1686) **if_statement** `if( 0 != mmioAdvance( m_hmmio, &m_mmioinfoOut, MMIO_WRITE ) )`
- [L1687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1687) **call_expression** `DXTRACE_ERR( TEXT("<string>"), E_FAIL )`
- [L1687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1687) **call_expression** `TEXT("<string>")`
- [L1687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1687) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), E_FAIL );`
- [L1690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1690) **assignment_expression** `*((BYTE*)m_mmioinfoOut.pchNext) = *((BYTE*)pbSrcData+cT)`
- [L1690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1690) **binary_expression** `(BYTE*)pbSrcData+cT`
- [L1690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1690) **cast_expression** `(BYTE*)m_mmioinfoOut.pchNext`
- [L1690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1690) **cast_expression** `(BYTE*)pbSrcData`
- [L1691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1691) **cast_expression** `(BYTE*)m_mmioinfoOut.pchNext++`
- [L1691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1691) **update_expression** `m_mmioinfoOut.pchNext++`
- [L1693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1693) **update_expression** `(*pnSizeWrote)++`
- [L1696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1696) **return_statement** `return S_OK;`


### CSoundManager::EnumDevice — [L1699–1716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1699-L1716)

`HRESULT CSoundManager::EnumDevice ( HWND hWnd, int DlgItemID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1704) **assignment_expression** `m_DlgID = DlgItemID`
- [L1707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1707) **call_expression** `GetDlgItem( hWnd, m_DlgID )`
- [L1707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1707) **init_declarator** `hSoundDeviceCombo = GetDlgItem( hWnd, m_DlgID )`
- [L1708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1708) **cast_expression** `(LPDSENUMCALLBACK)DSoundEnumCallback`
- [L1708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1708) **if_statement** `if( FAILED( hr = DirectSoundEnumerate( (LPDSENUMCALLBACK)DSoundEnumCallback, (VOID*)hSoundDeviceCombo ) ) )`
- [L1708–1709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1708-L1709) **assignment_expression** `hr = DirectSoundEnumerate( (LPDSENUMCALLBACK)DSoundEnumCallback, (VOID*)hSoundDeviceCombo )`
- [L1708–1709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1708-L1709) **call_expression** `DirectSoundEnumerate( (LPDSENUMCALLBACK)DSoundEnumCallback, (VOID*)hSoundDeviceCombo )`
- [L1708–1709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1708-L1709) **call_expression** `FAILED( hr = DirectSoundEnumerate( (LPDSENUMCALLBACK)DSoundEnumCallback, (VOID*)hSoundDeviceCombo ) )`
- [L1709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1709) **cast_expression** `(VOID*)hSoundDeviceCombo`
- [L1710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1710) **call_expression** `DXTRACE_ERR( TEXT("<string>"), hr )`
- [L1710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1710) **call_expression** `TEXT("<string>")`
- [L1710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1710) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), hr );`
- [L1713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1713) **call_expression** `SendMessage( hSoundDeviceCombo, CB_SETCURSEL, 0, 0 )`
- [L1715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1715) **return_statement** `return S_OK;`


### CSoundManager::DSoundEnumCallback — [L1722–1755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1722-L1755)

`INT_PTR CALLBACK CSoundManager::DSoundEnumCallback( GUID* pGUID, LPSTR strDesc, LPSTR strDrvName, VOID* pContext )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1727) **init_declarator** `dwAudioDriverIndex = 0`
- [L1729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1729) **init_declarator** `* pTemp = NULL`
- [L1731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1731) **if_statement** `if( pGUID )`
- [L1733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1733) **binary_expression** `dwAudioDriverIndex >= 20`
- [L1733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1733) **if_statement** `if( dwAudioDriverIndex >= 20 )`
- [L1734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1734) **return_statement** `return TRUE;`
- [L1736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1736) **assignment_expression** `pTemp = &AudioDriverGUIDs[dwAudioDriverIndex++]`
- [L1736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1736) **update_expression** `dwAudioDriverIndex++`
- [L1737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1737) **call_expression** `memcpy( pTemp, pGUID, sizeof(GUID) )`
- [L1737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1737) **sizeof_expression** `sizeof(GUID)`
- [L1740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1740) **cast_expression** `(HWND)pContext`
- [L1740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1740) **init_declarator** `hSoundDeviceCombo = (HWND)pContext`
- [L1743–1744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1743-L1744) **call_expression** `SendMessage( hSoundDeviceCombo, CB_ADDSTRING, 0, (LPARAM) (LPCTSTR) strDesc )`
- [L1744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1744) **cast_expression** `(LPARAM) (LPCTSTR) strDesc`
- [L1744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1744) **cast_expression** `(LPCTSTR) strDesc`
- [L1747–1748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1747-L1748) **call_expression** `SendMessage( hSoundDeviceCombo, CB_FINDSTRING, 0, (LPARAM) (LPCTSTR) strDesc )`
- [L1747–1748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1747-L1748) **cast_expression** `(INT)SendMessage( hSoundDeviceCombo, CB_FINDSTRING, 0, (LPARAM) (LPCTSTR) strDesc )`
- [L1747–1748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1747-L1748) **init_declarator** `nIndex = (INT)SendMessage( hSoundDeviceCombo, CB_FINDSTRING, 0, (LPARAM) (LPCTSTR) strDesc )`
- [L1748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1748) **cast_expression** `(LPARAM) (LPCTSTR) strDesc`
- [L1748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1748) **cast_expression** `(LPCTSTR) strDesc`
- [L1751–1752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1751-L1752) **call_expression** `SendMessage( hSoundDeviceCombo, CB_SETITEMDATA, nIndex, (LPARAM) pTemp )`
- [L1752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1752) **cast_expression** `(LPARAM) pTemp`
- [L1754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1754) **return_statement** `return TRUE;`


### CSoundFXManager::CSoundFXManager — [L1761–1788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1761-L1788)

`CSoundFXManager::CSoundFXManager( )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1763) **assignment_expression** `m_lpChorus = NULL`
- [L1764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1764) **assignment_expression** `m_lpCompressor = NULL`
- [L1765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1765) **assignment_expression** `m_lpDistortion = NULL`
- [L1766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1766) **assignment_expression** `m_lpEcho = NULL`
- [L1767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1767) **assignment_expression** `m_lpFlanger = NULL`
- [L1768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1768) **assignment_expression** `m_lpGargle = NULL`
- [L1769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1769) **assignment_expression** `m_lpParamEq = NULL`
- [L1770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1770) **assignment_expression** `m_lpReverb = NULL`
- [L1772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1772) **call_expression** `SecureZeroMemory( &m_paramsChorus, sizeof( DSFXChorus ) )`
- [L1772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1772) **sizeof_expression** `sizeof( DSFXChorus )`
- [L1773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1773) **call_expression** `SecureZeroMemory( &m_paramsCompressor, sizeof( DSFXCompressor ) )`
- [L1773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1773) **sizeof_expression** `sizeof( DSFXCompressor )`
- [L1774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1774) **call_expression** `SecureZeroMemory( &m_paramsDistortion, sizeof( DSFXDistortion ) )`
- [L1774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1774) **sizeof_expression** `sizeof( DSFXDistortion )`
- [L1775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1775) **call_expression** `SecureZeroMemory( &m_paramsFlanger, sizeof( DSFXFlanger ) )`
- [L1775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1775) **sizeof_expression** `sizeof( DSFXFlanger )`
- [L1776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1776) **call_expression** `SecureZeroMemory( &m_paramsEcho, sizeof( DSFXEcho ) )`
- [L1776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1776) **sizeof_expression** `sizeof( DSFXEcho )`
- [L1777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1777) **call_expression** `SecureZeroMemory( &m_paramsGargle, sizeof( DSFXGargle ) )`
- [L1777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1777) **sizeof_expression** `sizeof( DSFXGargle )`
- [L1778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1778) **call_expression** `SecureZeroMemory( &m_paramsParamEq, sizeof( DSFXParamEq ) )`
- [L1778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1778) **sizeof_expression** `sizeof( DSFXParamEq )`
- [L1779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1779) **call_expression** `SecureZeroMemory( &m_paramsReverb, sizeof( DSFXWavesReverb ) )`
- [L1779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1779) **sizeof_expression** `sizeof( DSFXWavesReverb )`
- [L1781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1781) **assignment_expression** `m_dwNumFX = 0`
- [L1782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1782) **binary_expression** `sizeof( DSEFFECTDESC ) * eNUM_SFX`
- [L1782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1782) **call_expression** `SecureZeroMemory( m_rgFxDesc, sizeof( DSEFFECTDESC ) * eNUM_SFX )`
- [L1782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1782) **sizeof_expression** `sizeof( DSEFFECTDESC )`
- [L1783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1783) **binary_expression** `sizeof( GUID * ) * eNUM_SFX`
- [L1783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1783) **call_expression** `SecureZeroMemory( m_rgRefGuids, sizeof( GUID * ) * eNUM_SFX )`
- [L1783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1783) **sizeof_expression** `sizeof( GUID * )`
- [L1784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1784) **binary_expression** `sizeof(LPVOID*) * eNUM_SFX`
- [L1784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1784) **call_expression** `SecureZeroMemory( m_rgPtrs, sizeof(LPVOID*) * eNUM_SFX )`
- [L1784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1784) **sizeof_expression** `sizeof(LPVOID*)`
- [L1785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1785) **binary_expression** `sizeof( BOOL ) * eNUM_SFX`
- [L1785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1785) **call_expression** `SecureZeroMemory( m_rgLoaded, sizeof( BOOL ) * eNUM_SFX )`
- [L1785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1785) **sizeof_expression** `sizeof( BOOL )`
- [L1787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1787) **assignment_expression** `m_lpDSB8 = NULL`


### CSoundFXManager::~CSoundFXManager — [L1797–1804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1797-L1804)

`CSoundFXManager::~CSoundFXManager( )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1800) **call_expression** `DisableAllFX( )`
- [L1803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1803) **call_expression** `SAFE_RELEASE( m_lpDSB8 )`


### CSoundFXManager::Initialize — [L1815–1837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1815-L1837)

`HRESULT CSoundFXManager::Initialize( LPDIRECTSOUNDBUFFER lpDSB, BOOL bLoadDefaultParamValues )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1819) **if_statement** `if( m_lpDSB8 )`
- [L1822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1822) **call_expression** `DisableAllFX( )`
- [L1823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1823) **call_expression** `SAFE_RELEASE( m_lpDSB8 )`
- [L1826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1826) **binary_expression** `NULL == lpDSB`
- [L1826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1826) **if_statement** `if( NULL == lpDSB )`
- [L1827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1827) **return_statement** `return S_OK;`
- [L1830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1830) **assignment_expression** `hr = lpDSB->QueryInterface( IID_IDirectSoundBuffer8, (LPVOID*) &m_lpDSB8 )`
- [L1830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1830) **call_expression** `FAILED( hr = lpDSB->QueryInterface( IID_IDirectSoundBuffer8, (LPVOID*) &m_lpDSB8 ) )`
- [L1830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1830) **call_expression** `lpDSB->QueryInterface( IID_IDirectSoundBuffer8, (LPVOID*) &m_lpDSB8 )`
- [L1830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1830) **cast_expression** `(LPVOID*) &m_lpDSB8`
- [L1830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1830) **if_statement** `if( FAILED( hr = lpDSB->QueryInterface( IID_IDirectSoundBuffer8, (LPVOID*) &m_lpDSB8 ) ) )`
- [L1831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1831) **return_statement** `return hr;`
- [L1833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1833) **if_statement** `if( bLoadDefaultParamValues )`
- [L1834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1834) **call_expression** `LoadDefaultParamValues( )`
- [L1836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1836) **return_statement** `return S_OK;`


### CSoundFXManager::UnInitialize — [L1847–1852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1847-L1852)

`HRESULT CSoundFXManager::UnInitialize( )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1849](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1849) **call_expression** `Initialize( NULL, FALSE )`
- [L1851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1851) **return_statement** `return S_OK;`


### CSoundFXManager::LoadDefaultParamValues — [L1861–1900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1861-L1900)

`HRESULT CSoundFXManager::LoadDefaultParamValues( )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1865](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1865) **binary_expression** `NULL == m_lpDSB8`
- [L1865](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1865) **if_statement** `if( NULL == m_lpDSB8 )`
- [L1866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1866) **return_statement** `return E_FAIL;`
- [L1868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1868) **assignment_expression** `i = eSFX_chorus`
- [L1868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1868) **binary_expression** `i < eNUM_SFX`
- [L1868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1868) **for_statement** `for( i = eSFX_chorus; i < eNUM_SFX; i++ )`
- [L1868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1868) **update_expression** `i++`
- [L1869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1869) **call_expression** `SetFXEnable( i )`
- [L1871](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1871) **call_expression** `ActivateFX( )`
- [L1873](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1873) **if_statement** `if( m_lpChorus )`
- [L1874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1874) **call_expression** `m_lpChorus->GetAllParameters( &m_paramsChorus )`
- [L1876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1876) **if_statement** `if( m_lpCompressor )`
- [L1877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1877) **call_expression** `m_lpCompressor->GetAllParameters( &m_paramsCompressor )`
- [L1879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1879) **if_statement** `if( m_lpDistortion )`
- [L1880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1880) **call_expression** `m_lpDistortion->GetAllParameters( &m_paramsDistortion )`
- [L1882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1882) **if_statement** `if( m_lpEcho )`
- [L1883](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1883) **call_expression** `m_lpEcho->GetAllParameters( &m_paramsEcho )`
- [L1885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1885) **if_statement** `if( m_lpFlanger )`
- [L1886](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1886) **call_expression** `m_lpFlanger->GetAllParameters( &m_paramsFlanger )`
- [L1888](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1888) **if_statement** `if( m_lpGargle )`
- [L1889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1889) **call_expression** `m_lpGargle->GetAllParameters( &m_paramsGargle )`
- [L1891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1891) **if_statement** `if( m_lpParamEq )`
- [L1892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1892) **call_expression** `m_lpParamEq->GetAllParameters( &m_paramsParamEq )`
- [L1894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1894) **if_statement** `if( m_lpReverb )`
- [L1895](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1895) **call_expression** `m_lpReverb->GetAllParameters( &m_paramsReverb )`
- [L1897](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1897) **call_expression** `DisableAllFX( )`
- [L1899](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1899) **return_statement** `return S_OK;`


### CSoundFXManager::LoadCurrentFXParameters — [L1909–1936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1909-L1936)

`HRESULT CSoundFXManager::LoadCurrentFXParameters( )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1911) **if_statement** `if( m_lpChorus )`
- [L1912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1912) **call_expression** `m_lpChorus->SetAllParameters( &m_paramsChorus )`
- [L1914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1914) **if_statement** `if( m_lpCompressor )`
- [L1915](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1915) **call_expression** `m_lpCompressor->SetAllParameters( &m_paramsCompressor )`
- [L1917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1917) **if_statement** `if( m_lpDistortion )`
- [L1918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1918) **call_expression** `m_lpDistortion->SetAllParameters( &m_paramsDistortion )`
- [L1920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1920) **if_statement** `if( m_lpEcho )`
- [L1921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1921) **call_expression** `m_lpEcho->SetAllParameters( &m_paramsEcho )`
- [L1923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1923) **if_statement** `if( m_lpFlanger )`
- [L1924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1924) **call_expression** `m_lpFlanger->SetAllParameters( &m_paramsFlanger )`
- [L1926](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1926) **if_statement** `if( m_lpGargle )`
- [L1927](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1927) **call_expression** `m_lpGargle->SetAllParameters( &m_paramsGargle )`
- [L1929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1929) **if_statement** `if( m_lpParamEq )`
- [L1930](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1930) **call_expression** `m_lpParamEq->SetAllParameters( &m_paramsParamEq )`
- [L1932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1932) **if_statement** `if( m_lpReverb )`
- [L1933](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1933) **call_expression** `m_lpReverb->SetAllParameters( &m_paramsReverb )`
- [L1935](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1935) **return_statement** `return S_OK;`


### CSoundFXManager::SetFXEnable — [L1942–1994](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1942-L1994)

`HRESULT CSoundFXManager::SetFXEnable( DWORD esfxType )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1946) **binary_expression** `esfxType >= eNUM_SFX`
- [L1946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1946) **if_statement** `if( esfxType >= eNUM_SFX )`
- [L1947](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1947) **return_statement** `return E_FAIL;`
- [L1949](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1949) **if_statement** `if( m_rgLoaded[esfxType] )`
- [L1950](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1950) **return_statement** `return S_FALSE;`
- [L1952](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1952) **assignment_expression** `m_rgLoaded[esfxType] = TRUE`
- [L1954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1954) **switch_statement** `switch ( esfxType )`
- [L1956](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1956) **case_statement** `case eSFX_chorus`
- [L1957–1958](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1957-L1958) **assignment_expression** `hr = EnableGenericFX( GUID_DSFX_STANDARD_CHORUS, IID_IDirectSoundFXChorus8, (LPVOID*) &m_lpChorus )`
- [L1957–1958](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1957-L1958) **call_expression** `EnableGenericFX( GUID_DSFX_STANDARD_CHORUS, IID_IDirectSoundFXChorus8, (LPVOID*) &m_lpChorus )`
- [L1958](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1958) **cast_expression** `(LPVOID*) &m_lpChorus`
- [L1959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1959) **break_statement** `break;`
- [L1960](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1960) **case_statement** `case eSFX_compressor`
- [L1961–1962](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1961-L1962) **assignment_expression** `hr = EnableGenericFX( GUID_DSFX_STANDARD_COMPRESSOR, IID_IDirectSoundFXCompressor8, (LPVOID*) &m_lpCompressor )`
- [L1961–1962](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1961-L1962) **call_expression** `EnableGenericFX( GUID_DSFX_STANDARD_COMPRESSOR, IID_IDirectSoundFXCompressor8, (LPVOID*) &m_lpCompressor )`
- [L1962](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1962) **cast_expression** `(LPVOID*) &m_lpCompressor`
- [L1963](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1963) **break_statement** `break;`
- [L1964](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1964) **case_statement** `case eSFX_distortion`
- [L1965–1966](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1965-L1966) **assignment_expression** `hr = EnableGenericFX( GUID_DSFX_STANDARD_DISTORTION, IID_IDirectSoundFXDistortion8, (LPVOID*) &m_lpDistortion )`
- [L1965–1966](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1965-L1966) **call_expression** `EnableGenericFX( GUID_DSFX_STANDARD_DISTORTION, IID_IDirectSoundFXDistortion8, (LPVOID*) &m_lpDistortion )`
- [L1966](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1966) **cast_expression** `(LPVOID*) &m_lpDistortion`
- [L1967](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1967) **break_statement** `break;`
- [L1968](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1968) **case_statement** `case eSFX_echo`
- [L1969–1970](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1969-L1970) **assignment_expression** `hr = EnableGenericFX( GUID_DSFX_STANDARD_ECHO, IID_IDirectSoundFXEcho8, (LPVOID*) &m_lpEcho )`
- [L1969–1970](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1969-L1970) **call_expression** `EnableGenericFX( GUID_DSFX_STANDARD_ECHO, IID_IDirectSoundFXEcho8, (LPVOID*) &m_lpEcho )`
- [L1970](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1970) **cast_expression** `(LPVOID*) &m_lpEcho`
- [L1971](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1971) **break_statement** `break;`
- [L1972](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1972) **case_statement** `case eSFX_flanger`
- [L1973–1974](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1973-L1974) **assignment_expression** `hr = EnableGenericFX( GUID_DSFX_STANDARD_FLANGER, IID_IDirectSoundFXFlanger8, (LPVOID*) &m_lpFlanger )`
- [L1973–1974](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1973-L1974) **call_expression** `EnableGenericFX( GUID_DSFX_STANDARD_FLANGER, IID_IDirectSoundFXFlanger8, (LPVOID*) &m_lpFlanger )`
- [L1974](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1974) **cast_expression** `(LPVOID*) &m_lpFlanger`
- [L1975](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1975) **break_statement** `break;`
- [L1976](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1976) **case_statement** `case eSFX_gargle`
- [L1977–1978](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1977-L1978) **assignment_expression** `hr = EnableGenericFX( GUID_DSFX_STANDARD_GARGLE, IID_IDirectSoundFXGargle8, (LPVOID*) &m_lpGargle )`
- [L1977–1978](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1977-L1978) **call_expression** `EnableGenericFX( GUID_DSFX_STANDARD_GARGLE, IID_IDirectSoundFXGargle8, (LPVOID*) &m_lpGargle )`
- [L1978](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1978) **cast_expression** `(LPVOID*) &m_lpGargle`
- [L1979](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1979) **break_statement** `break;`
- [L1980](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1980) **case_statement** `case eSFX_parameq`
- [L1981–1982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1981-L1982) **assignment_expression** `hr = EnableGenericFX( GUID_DSFX_STANDARD_PARAMEQ, IID_IDirectSoundFXParamEq8, (LPVOID*) &m_lpParamEq )`
- [L1981–1982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1981-L1982) **call_expression** `EnableGenericFX( GUID_DSFX_STANDARD_PARAMEQ, IID_IDirectSoundFXParamEq8, (LPVOID*) &m_lpParamEq )`
- [L1982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1982) **cast_expression** `(LPVOID*) &m_lpParamEq`
- [L1983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1983) **break_statement** `break;`
- [L1984](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1984) **case_statement** `case eSFX_reverb`
- [L1985–1986](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1985-L1986) **assignment_expression** `hr = EnableGenericFX( GUID_DSFX_WAVES_REVERB, IID_IDirectSoundFXWavesReverb8, (LPVOID*) &m_lpReverb )`
- [L1985–1986](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1985-L1986) **call_expression** `EnableGenericFX( GUID_DSFX_WAVES_REVERB, IID_IDirectSoundFXWavesReverb8, (LPVOID*) &m_lpReverb )`
- [L1986](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1986) **cast_expression** `(LPVOID*) &m_lpReverb`
- [L1987](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1987) **break_statement** `break;`
- [L1988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1988) **case_statement** `default`
- [L1989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1989) **assignment_expression** `hr = E_FAIL`
- [L1990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1990) **break_statement** `break;`
- [L1993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L1993) **return_statement** `return hr;`


### CSoundFXManager::DisableAllFX — [L2004–2033](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L2004-L2033)

`HRESULT CSoundFXManager::DisableAllFX( )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2007](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L2007) **call_expression** `SAFE_RELEASE( m_lpChorus )`
- [L2008](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L2008) **call_expression** `SAFE_RELEASE( m_lpCompressor )`
- [L2009](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L2009) **call_expression** `SAFE_RELEASE( m_lpDistortion )`
- [L2010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L2010) **call_expression** `SAFE_RELEASE( m_lpEcho )`
- [L2011](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L2011) **call_expression** `SAFE_RELEASE( m_lpFlanger )`
- [L2012](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L2012) **call_expression** `SAFE_RELEASE( m_lpGargle )`
- [L2013](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L2013) **call_expression** `SAFE_RELEASE( m_lpParamEq )`
- [L2014](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L2014) **call_expression** `SAFE_RELEASE( m_lpReverb )`
- [L2016](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L2016) **assignment_expression** `m_dwNumFX = 0`
- [L2017](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L2017) **binary_expression** `sizeof( DSEFFECTDESC ) * eNUM_SFX`
- [L2017](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L2017) **call_expression** `SecureZeroMemory( m_rgFxDesc, sizeof( DSEFFECTDESC ) * eNUM_SFX )`
- [L2017](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L2017) **sizeof_expression** `sizeof( DSEFFECTDESC )`
- [L2018](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L2018) **binary_expression** `sizeof( GUID * ) * eNUM_SFX`
- [L2018](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L2018) **call_expression** `SecureZeroMemory( m_rgRefGuids, sizeof( GUID * ) * eNUM_SFX )`
- [L2018](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L2018) **sizeof_expression** `sizeof( GUID * )`
- [L2019](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L2019) **binary_expression** `sizeof(LPVOID*) * eNUM_SFX`
- [L2019](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L2019) **call_expression** `SecureZeroMemory( m_rgPtrs, sizeof(LPVOID*) * eNUM_SFX )`
- [L2019](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L2019) **sizeof_expression** `sizeof(LPVOID*)`
- [L2020](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L2020) **binary_expression** `sizeof( BOOL ) * eNUM_SFX`
- [L2020](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L2020) **call_expression** `SecureZeroMemory( m_rgLoaded, sizeof( BOOL ) * eNUM_SFX )`
- [L2020](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L2020) **sizeof_expression** `sizeof( BOOL )`
- [L2022](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L2022) **binary_expression** `NULL == m_lpDSB8`
- [L2022](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L2022) **if_statement** `if( NULL == m_lpDSB8 )`
- [L2023](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L2023) **return_statement** `return E_FAIL;`
- [L2026](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L2026) **if_statement** `if( m_lpDSB8 )`
- [L2027](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L2027) **call_expression** `m_lpDSB8->Stop()`
- [L2030](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L2030) **call_expression** `m_lpDSB8->SetFX( 0, NULL, NULL )`
- [L2032](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L2032) **return_statement** `return S_OK;`


### CSoundFXManager::ActivateFX — [L2042–2063](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L2042-L2063)

`HRESULT CSoundFXManager::ActivateFX( )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2048](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L2048) **binary_expression** `NULL == m_lpDSB8`
- [L2048](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L2048) **if_statement** `if( NULL == m_lpDSB8 )`
- [L2049](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L2049) **return_statement** `return E_FAIL;`
- [L2051](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L2051) **binary_expression** `m_dwNumFX == 0`
- [L2051](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L2051) **if_statement** `if( m_dwNumFX == 0 )`
- [L2052](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L2052) **return_statement** `return S_FALSE;`
- [L2054](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L2054) **assignment_expression** `hr = m_lpDSB8->SetFX( m_dwNumFX, m_rgFxDesc, dwResults )`
- [L2054](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L2054) **call_expression** `FAILED( hr = m_lpDSB8->SetFX( m_dwNumFX, m_rgFxDesc, dwResults ) )`
- [L2054](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L2054) **call_expression** `m_lpDSB8->SetFX( m_dwNumFX, m_rgFxDesc, dwResults )`
- [L2054](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L2054) **if_statement** `if( FAILED( hr = m_lpDSB8->SetFX( m_dwNumFX, m_rgFxDesc, dwResults ) ) )`
- [L2055](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L2055) **return_statement** `return hr;`
- [L2058](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L2058) **assignment_expression** `i = 0`
- [L2058](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L2058) **binary_expression** `i < m_dwNumFX`
- [L2058](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L2058) **for_statement** `for( i = 0; i < m_dwNumFX; i++ )`
- [L2058](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L2058) **update_expression** `i++`
- [L2059](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L2059) **assignment_expression** `hr = m_lpDSB8->GetObjectInPath( m_rgFxDesc[i].guidDSFXClass, 0, *m_rgRefGuids[i], m_rgPtrs[i] )`
- [L2059](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L2059) **call_expression** `FAILED( hr = m_lpDSB8->GetObjectInPath( m_rgFxDesc[i].guidDSFXClass, 0, *m_rgRefGuids[i], m_rgPtrs[i] ) )`
- [L2059](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L2059) **call_expression** `m_lpDSB8->GetObjectInPath( m_rgFxDesc[i].guidDSFXClass, 0, *m_rgRefGuids[i], m_rgPtrs[i] )`
- [L2059](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L2059) **if_statement** `if( FAILED( hr = m_lpDSB8->GetObjectInPath( m_rgFxDesc[i].guidDSFXClass, 0, *m_rgRefGuids[i], m_rgPtrs[i] ) ) )`
- [L2060](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L2060) **call_expression** `DXTRACE_ERR( TEXT("<string>"), hr )`
- [L2060](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L2060) **call_expression** `TEXT("<string>")`
- [L2060](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L2060) **return_statement** `return DXTRACE_ERR( TEXT("<string>"), hr );`
- [L2062](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L2062) **return_statement** `return S_OK;`


### CSoundFXManager::EnableGenericFX — [L2073–2094](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L2073-L2094)

`HRESULT CSoundFXManager::EnableGenericFX( GUID guidSFXClass, REFGUID rguidInterface, LPVOID * ppObj )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2076](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L2076) **if_statement** `if( *ppObj )`
- [L2077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L2077) **return_statement** `return S_FALSE;`
- [L2079](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxFrame/dsutil.cpp#L2079) **binary_expression** `m_dwNumFX >= eNUM_SFX`
