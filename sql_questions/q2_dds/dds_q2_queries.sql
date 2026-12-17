USE dds_practice;

-- A. Different toner-associated part numbers per make (Laser + yield proxy)
SELECT d.make, COUNT(DISTINCT c.partNumber) AS different_toner_parts
FROM dds AS d
JOIN consumables AS c ON d.guid = c.guid
WHERE d.printTechnology = 'Laser'
  AND c.tcoCategory IN ('TCO_Normal_Yield', 'TCO_High_Yield')
  AND c.partNumber NOT IN ('NA', '')
GROUP BY d.make
ORDER BY d.make;

-- B. Highest and lowest Normal Yield consumable list price per region
SELECT d.region,
       MAX(c.listPrice) AS highest_price,
       MIN(c.listPrice) AS lowest_price
FROM dds AS d
JOIN consumables AS c ON d.guid = c.guid
WHERE c.tcoCategory = 'TCO_Normal_Yield'
GROUP BY d.region
ORDER BY d.region;

-- C. Device GUIDs with a consumable list price of at least 100, grouped by type
SELECT d.deviceType, d.guid
FROM dds AS d
JOIN consumables AS c ON d.guid = c.guid
WHERE c.listPrice >= 100
GROUP BY d.deviceType, d.guid
ORDER BY d.deviceType, d.guid;
